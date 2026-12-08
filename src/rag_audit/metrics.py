"""Ranking metrics over evidence items.

A question has n evidence items. For a ranked list of chunks, ``ranked_hits[i]``
is the set of evidence indices that the chunk at rank i+1 retrieves. Each
evidence item counts once, at the first rank that retrieves it, so two
overlapping chunks holding the same quote do not double the gain.
"""

from __future__ import annotations

import math
from collections.abc import Sequence


def first_hit_ranks(ranked_hits: Sequence[set[int]], n_items: int) -> list[int | None]:
    """1-based rank at which each evidence item is first retrieved (None if never)."""
    ranks: list[int | None] = [None] * n_items
    for rank, found in enumerate(ranked_hits, 1):
        for item in found:
            if 0 <= item < n_items and ranks[item] is None:
                ranks[item] = rank
    return ranks


def recall_at_k(ranks: Sequence[int | None], k: int) -> float:
    if not ranks:
        return 0.0
    return sum(1 for r in ranks if r is not None and r <= k) / len(ranks)


def reciprocal_rank(ranks: Sequence[int | None]) -> float:
    found = [r for r in ranks if r is not None]
    return 1.0 / min(found) if found else 0.0


def ndcg_at_k(ranks: Sequence[int | None], k: int) -> float:
    """Binary-gain nDCG where each evidence item contributes once at its first rank."""
    if not ranks:
        return 0.0
    dcg = sum(1.0 / math.log2(r + 1) for r in ranks if r is not None and r <= k)
    ideal = sum(1.0 / math.log2(i + 1) for i in range(1, min(len(ranks), k) + 1))
    return dcg / ideal if ideal else 0.0


def rrf_fuse(rankings: Sequence[Sequence[int]], k: int = 60, depth: int | None = None) -> list[int]:
    """Reciprocal rank fusion: score(d) = sum over lists of 1 / (k + rank).

    Ties go to the document with the better best rank, then the lower id, so
    the output does not depend on dict ordering.
    """
    scores: dict[int, float] = {}
    best: dict[int, int] = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + rank)
            best[doc] = min(best.get(doc, rank), rank)
    order = sorted(scores, key=lambda d: (-scores[d], best[d], d))
    return order[:depth] if depth else order


def rrf_scores(rankings: Sequence[Sequence[int]], k: int = 60) -> dict[int, float]:
    scores: dict[int, float] = {}
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (k + rank)
    return scores


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolated percentile, q in [0, 100]."""
    if not values:
        return float("nan")
    xs = sorted(values)
    pos = (len(xs) - 1) * q / 100
    lo = math.floor(pos)
    hi = math.ceil(pos)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)
