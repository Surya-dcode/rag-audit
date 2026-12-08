from collections import Counter

from conftest import CORPUS

from rag_audit.corpus import load_docs, load_questions, question_files
from rag_audit.textutil import sentence_spans


def test_shipped_corpus_loads_and_every_quote_is_located():
    docs = load_docs(CORPUS)
    questions = load_questions(question_files(CORPUS), docs)
    assert len(docs) == 150
    assert 100 <= len(questions) <= 200
    by_id = {d.id: d for d in docs}
    for q in questions:
        for ev in q.evidence:
            text = by_id[ev.doc_id].text[ev.start : ev.end]
            assert text.split() == ev.quote.split()
            assert "#" in ev.passage_id
    types = Counter(q.type for q in questions)
    assert set(types) == {"single", "multi", "unanswerable"}


def test_sentence_spans_keep_lines_separate():
    text = "## Heading\n\nFirst one. Second one.\n- item a\n1. Step one. Then more."
    got = [text[s.start : s.end] for s in sentence_spans(text)]
    assert got == [
        "## Heading",
        "First one.",
        "Second one.",
        "- item a",
        "1. Step one.",
        "Then more.",
    ]
