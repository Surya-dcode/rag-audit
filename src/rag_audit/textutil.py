"""Tokenizing, sentence splitting and small text helpers.

Token counts use a regex tokenizer (words and single punctuation marks). For
English prose it lands close to the counts of common BPE tokenizers, but it is
an approximation. It keeps the tool free of model downloads and makes chunk
boundaries exact character offsets.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

TOKEN_RE = re.compile(r"\w+(?:'\w+)?|[^\w\s]")
WORD_RE = re.compile(r"\w+(?:'\w+)?")
NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)*")
# A sentence ends at . ! or ? followed by whitespace and a capital, digit,
# quote, bracket or Markdown emphasis.
SENT_END_RE = re.compile(r"[.!?][\"')\]]*(\s+)(?=[A-Z0-9\"'(\[*])")

NO_SPLIT_RE = re.compile(r"(?:^\s*\d+\.|\b(?:e\.g|i\.e|vs|approx|Mr|Ms|Dr|No)\.)$", re.IGNORECASE)

STOPWORDS = frozenset(
    """a an and are as at be but by can do does for from has have how i if in into is it
    its me my no not of on or so that the their them then there these they this to was
    we what when where which who why will with you your yours our can't don't i'm""".split()  # noqa: SIM905
)


@dataclass(frozen=True)
class Span:
    start: int
    end: int


def token_spans(text: str) -> list[Span]:
    return [Span(m.start(), m.end()) for m in TOKEN_RE.finditer(text)]


def count_tokens(text: str) -> int:
    return sum(1 for _ in TOKEN_RE.finditer(text))


def words(text: str) -> list[str]:
    return [w.lower() for w in WORD_RE.findall(text)]


def content_words(text: str) -> list[str]:
    return [w for w in words(text) if w not in STOPWORDS]


def numbers(text: str) -> set[str]:
    return {n.replace(",", "") for n in NUMBER_RE.findall(text)}


def sentence_spans(text: str, start: int = 0, end: int | None = None) -> list[Span]:
    """Split text[start:end] into sentences. Each line is split on its own, so
    headings and list items are always their own unit. Spans exclude
    surrounding whitespace."""
    end = len(text) if end is None else end
    spans: list[Span] = []
    pos = start
    while pos < end:
        nl = text.find("\n", pos, end)
        line_end = end if nl == -1 else nl
        line = text[pos:line_end]
        cursor = 0
        for m in SENT_END_RE.finditer(line):
            if NO_SPLIT_RE.search(line[cursor : m.start(1)]):
                continue  # a list marker such as "1." or an abbreviation
            _add_trimmed(spans, text, pos + cursor, pos + m.start(1))
            cursor = m.end()
        _add_trimmed(spans, text, pos + cursor, line_end)
        pos = line_end + 1
    return spans


def _add_trimmed(spans: list[Span], text: str, a: int, b: int) -> None:
    while a < b and text[a].isspace():
        a += 1
    while b > a and text[b - 1].isspace():
        b -= 1
    if b > a:
        spans.append(Span(a, b))


def split_sentences(text: str) -> list[str]:
    return [text[s.start : s.end] for s in sentence_spans(text)]


def find_span(haystack: str, needle: str) -> Span | None:
    """Find needle in haystack, treating any run of whitespace as equal."""
    parts = needle.split()
    if not parts:
        return None
    m = re.search(r"\s+".join(re.escape(p) for p in parts), haystack)
    return Span(m.start(), m.end()) if m else None


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
