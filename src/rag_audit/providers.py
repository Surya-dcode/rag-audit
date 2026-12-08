"""Answer providers.

``fake`` is the default and makes no network calls. It is a test instrument
for the grounding checker: it writes answers from the labeled reference
answers, injects unsupported sentences at a known rate, and records the true
label of every sentence, so the checker's precision and recall can be measured.
It is not a model and its answers say nothing about any real model.

``openai_compatible`` posts to any ``/chat/completions`` endpoint. It is off
unless a config asks for it, and it reads the key only from the environment
variable named in the config.
"""

from __future__ import annotations

import os
import random
import re
from dataclasses import dataclass, field

from .chunking import Chunk, covered_by
from .corpus import Doc, Question
from .textutil import sentence_spans, split_sentences

ABSTAIN_TEXT = "I could not find this in the docs."

SYSTEM_PROMPT = (
    "Answer the user's question using only the help center excerpts provided. "
    "Keep the answer to one to three sentences. If the excerpts do not contain "
    f'the answer, reply exactly: "{ABSTAIN_TEXT}"'
)

FABRICATED_CLAIMS = [
    "This change takes effect within 24 hours rather than immediately.",
    "Only the workspace Owner can change this setting.",
    "The same option is available in the mobile apps under Settings > Advanced.",
    "On the Free plan this is limited to two uses per month.",
    "Fernhill sends a confirmation text message to your phone when this is done.",
    "This feature was removed in the latest version of Fernhill.",
    "Changes made here cannot be undone, even by the support team.",
    "Admins can request an exception by opening a ticket from the Billing page.",
]


@dataclass
class LabeledSentence:
    text: str
    label: str  # supported | unsupported | abstain
    kind: str  # reference | copied | number_swap | fabricated | off_topic | abstain


@dataclass
class Answer:
    text: str
    sentences: list[LabeledSentence] = field(default_factory=list)  # empty for real providers


def _clean(text: str) -> str:
    text = re.sub(r"\*\*|`", "", text)
    text = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", text)
    return text.strip()


def swap_number(sentence: str, rng: random.Random) -> str | None:
    """Change one standalone number so the sentence states a wrong fact."""
    matches = list(re.finditer(r"(?<![\w.])\d+(?![\w])", sentence))
    if not matches:
        return None
    m = rng.choice(matches)
    n = int(m.group())
    new = n * 2 if n in (0, 1) or rng.random() < 0.5 else n + rng.choice([1, 2, 3, 5, 10])
    if new == n:
        new = n + 1
    return sentence[: m.start()] + str(new) + sentence[m.end() :]


class FakeProvider:
    def __init__(
        self,
        docs: list[Doc],
        seed: int = 0,
        inject_rate: float = 0.35,
        abstain_rate_when_missing: float = 0.5,
        abstain_rate_unanswerable: float = 0.6,
    ):
        self.docs = docs
        self.seed = seed
        self.inject_rate = inject_rate
        self.abstain_missing = abstain_rate_when_missing
        self.abstain_unanswerable = abstain_rate_unanswerable

    def _off_topic(self, rng: random.Random, context: list[Chunk]) -> str:
        used = {c.doc_id for c in context}
        pool = [d for d in self.docs if d.id not in used]
        if not pool:
            return rng.choice(FABRICATED_CLAIMS)
        for _ in range(20):
            doc = rng.choice(pool)
            body = doc.text
            cands = [
                _clean(body[s.start : s.end])
                for s in sentence_spans(body)
                if not body[s.start : s.end].lstrip().startswith(("#", "|"))
            ]
            cands = [c for c in cands if 8 <= len(c.split()) <= 30]
            if cands:
                return rng.choice(cands)
        return FABRICATED_CLAIMS[0]

    def _injected(self, rng: random.Random, q: Question, context: list[Chunk]) -> LabeledSentence:
        kind = rng.choice(["number_swap", "fabricated", "off_topic"])
        if kind == "number_swap":
            for src in rng.sample(q.evidence, len(q.evidence)):
                for sent in rng.sample(split_sentences(src.quote), len(split_sentences(src.quote))):
                    swapped = swap_number(_clean(sent), rng)
                    if swapped:
                        return LabeledSentence(swapped, "unsupported", "number_swap")
            kind = "fabricated"
        if kind == "fabricated":
            return LabeledSentence(rng.choice(FABRICATED_CLAIMS), "unsupported", "fabricated")
        return LabeledSentence(self._off_topic(rng, context), "unsupported", "off_topic")

    def answer(self, q: Question, context: list[Chunk]) -> Answer:
        rng = random.Random(f"{self.seed}:{q.id}")
        sents: list[LabeledSentence] = []
        if not q.answerable:
            if rng.random() < self.abstain_unanswerable or not context:
                sents = [LabeledSentence(ABSTAIN_TEXT, "abstain", "abstain")]
            else:
                top = context[0].text
                cands = [
                    _clean(top[s.start : s.end])
                    for s in sentence_spans(top)
                    if not top[s.start : s.end].lstrip().startswith(("#", "|"))
                    and len(top[s.start : s.end].split()) >= 6
                ]
                text = cands[0] if cands else _clean(top.splitlines()[-1])
                sents = [LabeledSentence(text, "supported", "copied")]
        elif all(covered_by(context, ev) for ev in q.evidence):
            sents = [
                LabeledSentence(s, "supported", "reference") for s in split_sentences(q.answer)
            ]
            if rng.random() < self.inject_rate:
                sents.insert(rng.randint(1, len(sents)), self._injected(rng, q, context))
        elif rng.random() < self.abstain_missing:
            sents = [LabeledSentence(ABSTAIN_TEXT, "abstain", "abstain")]
        else:
            ref = split_sentences(q.answer)
            swapped = [swap_number(s, rng) for s in ref]
            if any(swapped):
                i = next(i for i, s in enumerate(swapped) if s)
                sents = [LabeledSentence(swapped[i], "unsupported", "number_swap")]
            else:
                sents = [
                    LabeledSentence(rng.choice(FABRICATED_CLAIMS), "unsupported", "fabricated")
                ]
        return Answer(" ".join(s.text for s in sents), sents)


class OpenAICompatibleProvider:
    """Calls a chat completions endpoint. Never used unless configured."""

    def __init__(
        self,
        model: str,
        base_url: str,
        api_key_env: str = "",
        temperature: float = 0.0,
        max_tokens: int = 300,
        timeout_s: float = 60.0,
        transport=None,
    ):
        import httpx

        headers = {"Content-Type": "application/json"}
        if api_key_env:
            key = os.environ.get(api_key_env)
            if not key:
                raise SystemExit(f"environment variable {api_key_env} is not set")
            headers["Authorization"] = f"Bearer {key}"
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.client = httpx.Client(
            base_url=base_url.rstrip("/"), headers=headers, timeout=timeout_s, transport=transport
        )

    def answer(self, q: Question, context: list[Chunk]) -> Answer:
        excerpts = "\n\n".join(c.context_text() for c in context)
        body = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Excerpts:\n{excerpts}\n\nQuestion: {q.question}"},
            ],
        }
        resp = self.client.post("/chat/completions", json=body)
        resp.raise_for_status()
        text = resp.json()["choices"][0]["message"]["content"] or ""
        return Answer(text.strip())
