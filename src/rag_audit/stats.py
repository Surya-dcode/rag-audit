"""Paired bootstrap confidence intervals for metric differences."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict, dataclass

import numpy as np


@dataclass
class DiffCI:
    mean_a: float
    mean_b: float
    diff: float  # mean_b - mean_a
    lo: float
    hi: float
    p_not_better: float  # share of resamples where b - a <= 0
    n: int

    @property
    def significant(self) -> bool:
        return self.lo > 0 or self.hi < 0

    def to_dict(self) -> dict:
        return {k: round(v, 4) if isinstance(v, float) else v for k, v in asdict(self).items()}


def paired_bootstrap(
    a: Sequence[float],
    b: Sequence[float],
    resamples: int = 2000,
    seed: int = 0,
    confidence: float = 0.95,
) -> DiffCI:
    """Resample questions with replacement and recompute mean(b) - mean(a).

    Both systems are scored on the same questions, so resampling pairs keeps
    the per-question correlation and gives a tighter, honest interval.
    """
    xa = np.asarray(a, dtype=float)
    xb = np.asarray(b, dtype=float)
    if xa.shape != xb.shape:
        raise ValueError("a and b must score the same questions")
    n = len(xa)
    if n == 0:
        raise ValueError("no questions to compare")
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, n, size=(resamples, n))
    diffs = (xb[idx] - xa[idx]).mean(axis=1)
    alpha = (1 - confidence) / 2
    return DiffCI(
        mean_a=float(xa.mean()),
        mean_b=float(xb.mean()),
        diff=float(xb.mean() - xa.mean()),
        lo=float(np.quantile(diffs, alpha)),
        hi=float(np.quantile(diffs, 1 - alpha)),
        p_not_better=float((diffs <= 0).mean()),
        n=n,
    )
