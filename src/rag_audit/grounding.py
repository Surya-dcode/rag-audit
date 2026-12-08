"""Sentence-level grounding check for answers.

For each answer sentence:

- ``overlap``: share of the sentence's content words found in the best single
  context chunk (a quote-overlap score).
- ``numbers_ok``: every number in the sentence appears somewhere in the context.
- ``nli``: highest entailment probability from an NLI cross-encoder over the
  ``nli_top_premises`` premises that share the most words with the sentence.
  A premise is a window of ``nli_window`` consecutive context sentences (or a
  whole chunk with ``nli_premise: chunk``).

A sentence is supported when ``numbers_ok and (nli >= entail_threshold or
overlap >= overlap_threshold)``. The two single-signal rules are kept too, so
the report can show what each signal adds.

Sentences with fewer than ``min_content_words`` content words ("Yes.") are
only checked for numbers. Abstentions ("not in the docs") are detected with patterns and are not
checked for support. An answer to a question labeled unanswerable that does
not abstain is flagged separately.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field

from .chunking import Chunk
from .models import NLIModel
from .textutil import content_words, numbers, sentence_spans, split_sentences

ABSTAIN_RE = re.compile(
    r"\b(could not find|couldn't find|can't find|cannot find|not (?:in|covered (?:in|by)|"
    r"mentioned in|stated in) the (?:docs|documentation|help center|excerpts|context)|"
    r"no information (?:about|on)|(?:docs|excerpts|context) do(?:es)? not (?:say|mention|cover)|"
    r"i don't know|i do not know)\b",
    re.IGNORECASE,
)

RULES = ("combined", "nli_only", "overlap_only")


@dataclass
class GroundingConfig:
    nli_model: str = "cross-encoder/nli-deberta-v3-small"
    entail_threshold: float = 0.5
    overlap_threshold: float = 0.8
    nli_premise: str = "window"  # window | chunk
    nli_window: int = 2  # sentences per premise window
    nli_top_premises: int = 4  # premises tried per sentence, picked by word overlap
    min_content_words: int = 3  # shorter sentences ("Yes.") are not checked


@dataclass
class SentenceCheck:
    text: str
    abstain: bool
    overlap: float = 0.0
    numbers_ok: bool = True
    short: bool = False
    nli: float = 0.0
    verdict: dict[str, bool] = field(default_factory=dict)  # rule -> supported

    @property
    def supported(self) -> bool:
        return self.verdict.get("combined", True)


@dataclass
class AnswerCheck:
    sentences: list[SentenceCheck]

    @property
    def abstained(self) -> bool:
        return any(s.abstain for s in self.sentences)

    @property
    def unsupported(self) -> list[SentenceCheck]:
        return [s for s in self.sentences if not s.abstain and not s.supported]

    def to_dict(self) -> dict:
        return {
            "abstained": self.abstained,
            "sentences": [asdict(s) for s in self.sentences],
        }


def _plain(text: str) -> str:
    return re.sub(r"\*\*|`|^#+\s*", "", text, flags=re.MULTILINE)


def _premises(context: list[Chunk], hyp_words: set[str], cfg: GroundingConfig) -> list[str]:
    """Pick NLI premises: whole chunks, or windows of consecutive sentences.

    Small NLI models are trained on sentence-length premises; given a whole
    chunk they often answer "neutral" for a sentence the chunk plainly states.
    """
    if cfg.nli_premise == "chunk":
        cands = [_plain(c.text) for c in context]
    else:
        cands = []
        for c in context:
            text = _plain(c.text)
            spans = sentence_spans(text)
            for i in range(len(spans)):
                j = min(i + cfg.nli_window, len(spans)) - 1
                cands.append(text[spans[i].start : spans[j].end])
    scored = sorted(
        ((len(hyp_words & set(content_words(t))), n, t) for n, t in enumerate(cands)),
        key=lambda x: (-x[0], x[1]),
    )
    return [t for _, _, t in scored[: cfg.nli_top_premises]]


def check_answers(
    items: list[tuple[str, list[Chunk]]] | list[tuple[str, list[Chunk], list[str] | None]],
    nli: NLIModel,
    cfg: GroundingConfig,
) -> list[AnswerCheck]:
    """Check many (answer, context[, sentences]) items with one batched NLI call.

    Pass the answer's sentences when they are already known (the fake provider
    knows them); otherwise the answer is split with the built-in splitter.
    """
    checks: list[AnswerCheck] = []
    pairs: list[tuple[str, str]] = []
    owners: list[tuple[int, int]] = []
    for ai, item in enumerate(items):
        answer, context = item[0], item[1]
        given = item[2] if len(item) > 2 else None
        ctx_words = [set(content_words(_plain(c.text))) for c in context]
        ctx_numbers = set().union(*(numbers(c.text) for c in context)) if context else set()
        sents = []
        for si, sent in enumerate(given if given is not None else split_sentences(answer)):
            if ABSTAIN_RE.search(sent):
                sents.append(SentenceCheck(sent, abstain=True))
                continue
            sw = set(content_words(sent))
            scores = [len(sw & cw) / max(1, len(sw)) for cw in ctx_words]
            sc = SentenceCheck(
                sent,
                abstain=False,
                overlap=max(scores, default=0.0),
                numbers_ok=numbers(sent) <= ctx_numbers,
                short=len(sw) < cfg.min_content_words,
            )
            sents.append(sc)
            if not sc.short:
                for prem in _premises(context, sw, cfg):
                    pairs.append((prem, sent))
                    owners.append((ai, si))
        checks.append(AnswerCheck(sents))
    probs = nli.entailment(pairs) if pairs else []
    for (ai, si), p in zip(owners, probs, strict=True):
        s = checks[ai].sentences[si]
        s.nli = max(s.nli, p)
    for check in checks:
        for s in check.sentences:
            if s.abstain:
                continue
            if s.short:
                # "Yes." or "Not by default." carry no checkable claim on their own
                s.verdict = {rule: s.numbers_ok for rule in RULES}
                continue
            by_nli = s.nli >= cfg.entail_threshold
            by_overlap = s.overlap >= cfg.overlap_threshold
            s.verdict = {
                "combined": s.numbers_ok and (by_nli or by_overlap),
                "nli_only": by_nli,
                "overlap_only": s.numbers_ok and by_overlap,
            }
    return checks


def _prf(tp: int, fp: int, fn: int) -> dict:
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "precision": p, "recall": r, "f1": f}


def evaluate_checker(labels: list[list[tuple[str, str]]], checks: list[AnswerCheck]) -> dict:
    """Score the checker against known sentence labels.

    ``labels[i]`` is a list of (label, kind) per sentence of answer i, as
    produced by the fake provider. The positive class is "unsupported": a
    true positive is an unsupported sentence the checker flagged.
    """
    out: dict = {"rules": {}, "recall_by_kind": {}, "counts": {}}
    rows = []
    for lab, check in zip(labels, checks, strict=True):
        if len(lab) != len(check.sentences):
            # sentence splits disagree; align by position and skip extras
            n = min(len(lab), len(check.sentences))
            lab, sents = lab[:n], check.sentences[:n]
        else:
            sents = check.sentences
        for (label, kind), s in zip(lab, sents, strict=True):
            if label == "abstain" or s.abstain:
                continue
            rows.append((label, kind, s))
    for rule in RULES:
        tp = sum(1 for lab, _, s in rows if lab == "unsupported" and not s.verdict[rule])
        fp = sum(1 for lab, _, s in rows if lab == "supported" and not s.verdict[rule])
        fn = sum(1 for lab, _, s in rows if lab == "unsupported" and s.verdict[rule])
        out["rules"][rule] = _prf(tp, fp, fn)
    kinds = sorted({k for lab, k, _ in rows if lab == "unsupported"})
    for kind in kinds:
        sel = [s for lab, k, s in rows if lab == "unsupported" and k == kind]
        out["recall_by_kind"][kind] = {
            rule: sum(not s.verdict[rule] for s in sel) / len(sel) for rule in RULES
        }
        out["counts"][kind] = len(sel)
    sup = [s for lab, _, s in rows if lab == "supported"]
    out["counts"]["supported"] = len(sup)
    out["false_flag_rate_by_kind"] = {}
    for kind in sorted({k for lab, k, _ in rows if lab == "supported"}):
        sel = [s for lab, k, s in rows if lab == "supported" and k == kind]
        out["false_flag_rate_by_kind"][kind] = {
            rule: sum(not s.verdict[rule] for s in sel) / len(sel) for rule in RULES
        }
    return out
