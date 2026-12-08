import json

import httpx
import pytest
from conftest import TINY

from rag_audit.chunking import ChunkingConfig, chunk_docs
from rag_audit.corpus import load_docs, load_questions, question_files
from rag_audit.providers import ABSTAIN_TEXT, FakeProvider, OpenAICompatibleProvider, swap_number


@pytest.fixture(scope="module")
def tiny():
    docs = load_docs(TINY)
    qs = load_questions(question_files(TINY), docs)
    chunks = chunk_docs(docs, ChunkingConfig(strategy="heading"))
    return docs, qs, chunks


def test_swap_number_changes_the_number():
    import random

    out = swap_number("Codes last 30 days.", random.Random(0))
    assert out != "Codes last 30 days." and "days" in out
    assert swap_number("No digits here.", random.Random(0)) is None


def test_fake_is_deterministic_and_labeled(tiny):
    docs, qs, chunks = tiny
    p1 = FakeProvider(docs, seed=3, inject_rate=1.0)
    p2 = FakeProvider(docs, seed=3, inject_rate=1.0)
    for q in qs:
        a, b = p1.answer(q, chunks), p2.answer(q, chunks)
        assert a == b
        assert a.text == " ".join(s.text for s in a.sentences)
        if q.answerable:
            # all evidence is in context, inject_rate=1: exactly one unsupported sentence
            assert [s.label for s in a.sentences].count("unsupported") == 1


def test_fake_without_evidence_abstains_or_hallucinates(tiny):
    docs, qs, _ = tiny
    p = FakeProvider(docs, seed=0)
    for q in qs:
        a = p.answer(q, [])
        labels = {s.label for s in a.sentences}
        assert labels <= {"abstain", "unsupported"}
        if "abstain" in labels:
            assert a.text == ABSTAIN_TEXT


def test_openai_compatible_request_shape(tiny, monkeypatch):
    docs, qs, chunks = tiny
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        seen["auth"] = request.headers.get("authorization")
        seen["body"] = json.loads(request.content)
        return httpx.Response(200, json={"choices": [{"message": {"content": " Every 4 weeks. "}}]})

    monkeypatch.setenv("TEST_LLM_KEY", "k-123")
    p = OpenAICompatibleProvider(
        "some-model", "http://llm.local/v1", "TEST_LLM_KEY", transport=httpx.MockTransport(handler)
    )
    ans = p.answer(qs[0], chunks[:2])
    assert ans.text == "Every 4 weeks."
    assert seen["url"] == "http://llm.local/v1/chat/completions"
    assert seen["auth"] == "Bearer k-123"
    assert seen["body"]["model"] == "some-model"
    assert qs[0].question in seen["body"]["messages"][1]["content"]


def test_openai_compatible_needs_the_key(monkeypatch):
    monkeypatch.delenv("MISSING_KEY_VAR", raising=False)
    with pytest.raises(SystemExit):
        OpenAICompatibleProvider("m", "http://x", "MISSING_KEY_VAR")
