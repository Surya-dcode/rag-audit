"""Chunking strategies and the answer-split audit.

Every chunk is a character range of one document body, so it is always
possible to say exactly which part of a gold quote a chunk holds.

Strategies:

- ``fixed``: windows of ``size`` tokens, consecutive windows share ``overlap`` tokens.
- ``heading``: one chunk per Markdown section (heading line plus its body). A
  section longer than ``max_tokens`` is cut into fixed windows with ``overlap``.
- ``sentence``: windows of ``window`` sentences moving ``stride`` sentences at a
  time. Headings and list items count as sentences.
"""

from __future__ import annotations

from dataclasses import dataclass

from .corpus import HEADING_RE, Doc, Evidence
from .textutil import Span, count_tokens, sentence_spans, token_spans


@dataclass
class Chunk:
    id: str
    doc_id: str
    start: int
    end: int
    text: str
    title: str
    heading: str
    n_tokens: int

    def embed_text(self, prepend_title: bool) -> str:
        return f"{self.title}\n{self.text}" if prepend_title else self.text

    def context_text(self) -> str:
        """The text sent to the answering model for this chunk."""
        return f"[{self.doc_id}] {self.title}\n{self.text}"


@dataclass
class ChunkingConfig:
    strategy: str = "heading"
    size: int = 256  # fixed
    overlap: int = 32  # fixed, and heading sub-splits
    max_tokens: int = 384  # heading
    window: int = 4  # sentence
    stride: int = 3  # sentence
    prepend_title: bool = True

    def label(self) -> str:
        if self.strategy == "fixed":
            return f"fixed {self.size}/{self.overlap}"
        if self.strategy == "heading":
            return f"heading (max {self.max_tokens})"
        if self.strategy == "sentence":
            return f"sentence {self.window}/{self.stride}"
        return self.strategy


def _windows(tokens: list[Span], size: int, overlap: int) -> list[tuple[int, int]]:
    """Token index ranges [i, j) of size `size` sharing `overlap` tokens."""
    if size <= 0:
        raise ValueError("size must be positive")
    if not 0 <= overlap < size:
        raise ValueError("overlap must be >= 0 and smaller than size")
    n = len(tokens)
    out: list[tuple[int, int]] = []
    i = 0
    while i < n:
        j = min(i + size, n)
        out.append((i, j))
        if j == n:
            break
        i = j - overlap
    return out


def _fixed_ranges(text: str, start: int, end: int, size: int, overlap: int) -> list[Span]:
    toks = [Span(s.start + start, s.end + start) for s in token_spans(text[start:end])]
    return [Span(toks[i].start, toks[j - 1].end) for i, j in _windows(toks, size, overlap)]


def _section_ranges(text: str) -> list[Span]:
    starts = [m.start() for m in HEADING_RE.finditer(text)]
    if not starts or starts[0] != 0:
        starts = [0, *starts]
    bounds = [*starts, len(text)]
    out = []
    for a, b in zip(bounds, bounds[1:], strict=False):
        while b > a and text[b - 1].isspace():
            b -= 1
        if b > a:
            out.append(Span(a, b))
    return out


def chunk_ranges(doc: Doc, cfg: ChunkingConfig) -> list[Span]:
    text = doc.text
    if cfg.strategy == "fixed":
        return _fixed_ranges(text, 0, len(text), cfg.size, cfg.overlap)
    if cfg.strategy == "heading":
        out: list[Span] = []
        for sec in _section_ranges(text):
            if count_tokens(text[sec.start : sec.end]) <= cfg.max_tokens:
                out.append(sec)
            else:
                out.extend(_fixed_ranges(text, sec.start, sec.end, cfg.max_tokens, cfg.overlap))
        return out
    if cfg.strategy == "sentence":
        sents = sentence_spans(text)
        if cfg.window <= 0 or not 0 < cfg.stride <= cfg.window:
            raise ValueError("sentence chunking needs window > 0 and 0 < stride <= window")
        out = []
        i = 0
        while i < len(sents):
            j = min(i + cfg.window, len(sents))
            out.append(Span(sents[i].start, sents[j - 1].end))
            if j == len(sents):
                break
            i += cfg.stride
        return out
    raise ValueError(f"unknown chunking strategy {cfg.strategy!r}")


def chunk_docs(docs: list[Doc], cfg: ChunkingConfig) -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in docs:
        for n, span in enumerate(chunk_ranges(doc, cfg)):
            text = doc.text[span.start : span.end]
            chunks.append(
                Chunk(
                    id=f"{doc.id}::{n}",
                    doc_id=doc.id,
                    start=span.start,
                    end=span.end,
                    text=text,
                    title=doc.title,
                    heading=doc.heading_at(span.start),
                    n_tokens=count_tokens(text),
                )
            )
    return chunks


# ---- evidence vs chunks -------------------------------------------------


def overlap_chars(chunk: Chunk, ev: Evidence) -> int:
    if chunk.doc_id != ev.doc_id:
        return 0
    return max(0, min(chunk.end, ev.end) - max(chunk.start, ev.start))


def contains(chunk: Chunk, ev: Evidence) -> bool:
    return chunk.doc_id == ev.doc_id and chunk.start <= ev.start and chunk.end >= ev.end


def hits(chunk: Chunk, ev: Evidence, min_fraction: float = 0.5) -> bool:
    """A chunk counts as retrieving an evidence span when it holds at least
    `min_fraction` of the span's characters."""
    length = max(1, ev.end - ev.start)
    return overlap_chars(chunk, ev) / length >= min_fraction


def covered_by(chunks: list[Chunk], ev: Evidence) -> bool:
    """True when the union of the chunks covers every character of the span."""
    ranges = sorted((c.start, c.end) for c in chunks if c.doc_id == ev.doc_id)
    pos = ev.start
    for a, b in ranges:
        if a > pos:
            break
        pos = max(pos, b)
        if pos >= ev.end:
            return True
    return pos >= ev.end


def is_split(chunks_of_doc: list[Chunk], ev: Evidence) -> bool:
    """An answer span is split when no single chunk contains it whole."""
    return not any(contains(c, ev) for c in chunks_of_doc)


def chunk_stats(chunks: list[Chunk]) -> dict:
    sizes = sorted(c.n_tokens for c in chunks)
    n = len(sizes)
    return {
        "chunks": n,
        "tokens_total": sum(sizes),
        "tokens_mean": round(sum(sizes) / n, 1) if n else 0,
        "tokens_p50": sizes[n // 2] if n else 0,
        "tokens_max": sizes[-1] if n else 0,
    }
