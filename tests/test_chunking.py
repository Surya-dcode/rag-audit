import pytest
from conftest import CORPUS, TINY

from rag_audit.chunking import (
    Chunk,
    ChunkingConfig,
    chunk_docs,
    chunk_ranges,
    contains,
    covered_by,
    hits,
    is_split,
)
from rag_audit.corpus import Doc, Evidence, load_docs, load_questions, question_files
from rag_audit.textutil import count_tokens, find_span, token_spans

STRATEGIES = [
    ChunkingConfig(strategy="fixed", size=64, overlap=16),
    ChunkingConfig(strategy="fixed", size=256, overlap=0),
    ChunkingConfig(strategy="heading", max_tokens=120, overlap=20),
    ChunkingConfig(strategy="sentence", window=3, stride=2),
    ChunkingConfig(strategy="sentence", window=1, stride=1),
]


@pytest.fixture(scope="module")
def docs():
    return load_docs(CORPUS)


@pytest.mark.parametrize("cfg", STRATEGIES, ids=lambda c: c.label())
def test_no_text_lost(docs, cfg):
    """Every non-whitespace character of every document is in some chunk."""
    for doc in docs:
        covered = [False] * len(doc.text)
        for span in chunk_ranges(doc, cfg):
            assert 0 <= span.start < span.end <= len(doc.text)
            for i in range(span.start, span.end):
                covered[i] = True
        lost = [i for i, ch in enumerate(doc.text) if not ch.isspace() and not covered[i]]
        assert not lost, f"{doc.id}: lost text at {lost[:5]}"


@pytest.mark.parametrize("size,overlap", [(64, 16), (50, 0), (32, 31)])
def test_fixed_overlap_is_exact(docs, size, overlap):
    cfg = ChunkingConfig(strategy="fixed", size=size, overlap=overlap)
    for doc in docs[:20]:
        toks = token_spans(doc.text)
        starts = {t.start: i for i, t in enumerate(toks)}
        ends = {t.end: i for i, t in enumerate(toks)}
        spans = chunk_ranges(doc, cfg)
        windows = [(starts[s.start], ends[s.end] + 1) for s in spans]
        for i, j in windows[:-1]:
            assert j - i == size
        for (_, j1), (i2, _) in zip(windows, windows[1:], strict=False):
            assert j1 - i2 == overlap
        assert windows[-1][1] == len(toks)


def test_fixed_rejects_bad_overlap(docs):
    with pytest.raises(ValueError):
        chunk_ranges(docs[0], ChunkingConfig(strategy="fixed", size=10, overlap=10))


def test_heading_chunks_respect_max_tokens(docs):
    cfg = ChunkingConfig(strategy="heading", max_tokens=100, overlap=10)
    for c in chunk_docs(docs, cfg):
        assert c.n_tokens <= 100


def test_heading_chunks_start_at_headings():
    doc = Doc("d", "T", "", "# T\n\nIntro.\n\n## A\n\nAlpha text.\n\n## B\n\nBeta text.")
    chunks = chunk_docs([doc], ChunkingConfig(strategy="heading", max_tokens=100))
    assert [c.text for c in chunks] == [
        "# T\n\nIntro.",
        "## A\n\nAlpha text.",
        "## B\n\nBeta text.",
    ]
    assert [c.heading for c in chunks] == ["T", "A", "B"]


def test_sentence_windows():
    doc = Doc("d", "T", "", "One. Two. Three. Four. Five.")
    chunks = chunk_docs([doc], ChunkingConfig(strategy="sentence", window=2, stride=1))
    assert [c.text for c in chunks] == ["One. Two.", "Two. Three.", "Three. Four.", "Four. Five."]


def _chunk(start, end, doc_id="d"):
    return Chunk(f"{doc_id}::{start}", doc_id, start, end, "", "", "", 0)


def test_split_detection():
    ev = Evidence("d", "q", start=10, end=30)
    assert is_split([_chunk(0, 20), _chunk(20, 40)], ev)
    assert not is_split([_chunk(0, 20), _chunk(5, 35)], ev)
    assert not contains(_chunk(0, 30, doc_id="other"), ev)


def test_union_coverage_joins_halves():
    ev = Evidence("d", "q", start=10, end=30)
    assert covered_by([_chunk(0, 20), _chunk(20, 40)], ev)
    assert not covered_by([_chunk(0, 20), _chunk(21, 40)], ev)
    assert not covered_by([_chunk(0, 20)], ev)


def test_hit_needs_half_the_span():
    ev = Evidence("d", "q", start=0, end=20)
    assert hits(_chunk(0, 10), ev)
    assert not hits(_chunk(0, 9), ev)
    assert hits(_chunk(5, 9), ev, min_fraction=0.2)


def test_tiny_fixed_chunks_split_the_descale_steps():
    docs = load_docs(TINY)
    questions = load_questions(question_files(TINY), docs)
    small = chunk_docs(docs, ChunkingConfig(strategy="fixed", size=8, overlap=0))
    big = chunk_docs(docs, ChunkingConfig(strategy="fixed", size=200, overlap=0))
    ev = questions[0].evidence[0]
    assert count_tokens(ev.quote) > 8
    assert is_split([c for c in small if c.doc_id == ev.doc_id], ev)
    assert not is_split([c for c in big if c.doc_id == ev.doc_id], ev)


def test_quotes_found_whitespace_insensitive():
    span = find_span("alpha  beta\ngamma", "beta gamma")
    assert span is not None and (span.start, span.end) == (7, 17)
    assert find_span("alpha", "beta") is None
