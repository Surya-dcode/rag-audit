"""Context budget: how much of the gold evidence reaches the model for a given
number of context tokens, and what that costs in time and money.

Retrieval latency is measured. The model stage is an estimate from a simple
throughput model whose parameters the user sets in the config::

    llm_ms = overhead_ms + 1000 * prompt_tokens / prefill_tokens_per_s
                         + 1000 * output_tokens / decode_tokens_per_s
    cost   = prompt_tokens * price_in_per_mtok / 1e6 + output_tokens * price_out_per_mtok / 1e6
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .chunking import Chunk, covered_by
from .corpus import Question
from .textutil import count_tokens


@dataclass
class LLMCostModel:
    prefill_tokens_per_s: float = 1500.0
    decode_tokens_per_s: float = 60.0
    overhead_ms: float = 400.0
    output_tokens: int = 120
    prompt_overhead_tokens: int = 80  # system prompt and formatting
    price_in_per_mtok: float = 1.0
    price_out_per_mtok: float = 4.0

    def latency_ms(self, prompt_tokens: float) -> float:
        return (
            self.overhead_ms
            + 1000 * prompt_tokens / self.prefill_tokens_per_s
            + 1000 * self.output_tokens / self.decode_tokens_per_s
        )

    def cost(self, prompt_tokens: float) -> float:
        return (
            prompt_tokens * self.price_in_per_mtok / 1e6
            + self.output_tokens * self.price_out_per_mtok / 1e6
        )


def pack(ranking: list[int], chunks: list[Chunk], budget: int) -> list[int]:
    """Take chunks in rank order until the next one would exceed the budget."""
    used = 0
    out = []
    for i in ranking:
        cost = count_tokens(chunks[i].context_text())
        if used + cost > budget:
            break
        out.append(i)
        used += cost
    return out


def context_tokens(indices: list[int], chunks: list[Chunk]) -> int:
    return sum(count_tokens(chunks[i].context_text()) for i in indices)


def evidence_recall(question: Question, packed: list[Chunk]) -> float:
    """Share of the question's evidence spans fully present in the context."""
    if not question.evidence:
        return 0.0
    return sum(covered_by(packed, ev) for ev in question.evidence) / len(question.evidence)


def knee(xs: list[float], ys: list[float]) -> int | None:
    """Kneedle on a log2 x axis: the index where the normalised curve sits
    furthest above the straight line between its endpoints."""
    if len(xs) < 3:
        return None
    lx = [math.log2(x) for x in xs]
    y0, y1 = ys[0], max(ys)
    if y1 - y0 <= 1e-12:
        return None
    best, best_i = -1.0, None
    for i, (x, y) in enumerate(zip(lx, ys, strict=True)):
        xn = (x - lx[0]) / (lx[-1] - lx[0])
        yn = (y - y0) / (y1 - y0)
        if yn - xn > best:
            best, best_i = yn - xn, i
    return best_i


def budget_curve(
    rankings: list[list[int]],
    chunks: list[Chunk],
    questions: list[Question],
    budgets: list[int],
) -> list[dict]:
    rows = []
    answerable = [(qi, q) for qi, q in enumerate(questions) if q.answerable]
    for b in budgets:
        recalls, toks, full = [], [], 0
        for qi, q in answerable:
            packed_idx = pack(rankings[qi], chunks, b)
            packed = [chunks[i] for i in packed_idx]
            r = evidence_recall(q, packed)
            recalls.append(r)
            full += r == 1.0
            toks.append(context_tokens(packed_idx, chunks))
        n = max(1, len(answerable))
        rows.append(
            {
                "budget": b,
                "evidence_recall": sum(recalls) / n,
                "all_evidence_rate": full / n,
                "mean_context_tokens": sum(toks) / n,
            }
        )
    return rows
