import pytest

from rag_audit.stats import paired_bootstrap


def test_same_seed_same_interval():
    a = [0, 1, 0, 1, 1, 0, 0, 1, 0, 0] * 5
    b = [1, 1, 0, 1, 1, 1, 0, 1, 0, 1] * 5
    x = paired_bootstrap(a, b, resamples=500, seed=7)
    y = paired_bootstrap(a, b, resamples=500, seed=7)
    assert x == y
    z = paired_bootstrap(a, b, resamples=500, seed=8)
    assert (z.lo, z.hi) != (x.lo, x.hi)


def test_interval_contains_observed_difference():
    a = [0.0] * 30 + [1.0] * 30
    b = [1.0] * 40 + [0.0] * 20
    ci = paired_bootstrap(a, b, resamples=1000, seed=0)
    assert ci.diff == pytest.approx(b.count(1.0) / 60 - a.count(1.0) / 60)
    assert ci.lo <= ci.diff <= ci.hi


def test_identical_systems_give_zero_width_interval():
    a = [0.2, 0.5, 1.0, 0.0]
    ci = paired_bootstrap(a, a, resamples=200, seed=0)
    assert ci.diff == ci.lo == ci.hi == 0.0
    assert not ci.significant
    assert ci.p_not_better == 1.0


def test_one_question_flip_is_not_significant():
    # 150 questions, B wins exactly one more: the interval must include 0
    a = [1.0] * 100 + [0.0] * 50
    b = [1.0] * 101 + [0.0] * 49
    ci = paired_bootstrap(a, b, resamples=2000, seed=0)
    assert ci.lo <= 0 <= ci.hi


def test_mismatched_lengths_rejected():
    with pytest.raises(ValueError):
        paired_bootstrap([1, 0], [1], resamples=10)
