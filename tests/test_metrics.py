import math

import pytest

from rag_audit.metrics import (
    first_hit_ranks,
    ndcg_at_k,
    percentile,
    recall_at_k,
    reciprocal_rank,
    rrf_fuse,
    rrf_scores,
)


def test_first_hit_ranks_counts_each_item_once():
    # rank 1 hits nothing, rank 2 hits item 1, rank 3 hits items 0 and 1
    assert first_hit_ranks([set(), {1}, {0, 1}], 3) == [3, 2, None]


def test_recall_at_k_by_hand():
    ranks = [3, 2, None]
    assert recall_at_k(ranks, 1) == 0
    assert recall_at_k(ranks, 2) == pytest.approx(1 / 3)
    assert recall_at_k(ranks, 3) == pytest.approx(2 / 3)
    assert recall_at_k(ranks, 100) == pytest.approx(2 / 3)
    assert recall_at_k([], 5) == 0


def test_reciprocal_rank_uses_first_relevant():
    assert reciprocal_rank([4]) == 0.25
    assert reciprocal_rank([7, 2]) == 0.5
    assert reciprocal_rank([None]) == 0.0


def test_ndcg_single_item():
    assert ndcg_at_k([1], 10) == 1.0
    # one relevant item at rank 3: 1/log2(4) over ideal 1/log2(2)
    assert ndcg_at_k([3], 10) == pytest.approx(0.5)
    assert ndcg_at_k([11], 10) == 0.0


def test_ndcg_two_items_by_hand():
    # items found at ranks 1 and 4; ideal puts them at 1 and 2
    dcg = 1 / math.log2(2) + 1 / math.log2(5)
    idcg = 1 / math.log2(2) + 1 / math.log2(3)
    assert ndcg_at_k([1, 4], 10) == pytest.approx(dcg / idcg)
    # k smaller than the number of items caps the ideal
    assert ndcg_at_k([1, 4], 1) == pytest.approx(1.0)


def test_rrf_by_hand():
    a = [10, 20, 30]
    b = [30, 10, 40]
    scores = rrf_scores([a, b], k=60)
    assert scores[10] == pytest.approx(1 / 61 + 1 / 62)
    assert scores[30] == pytest.approx(1 / 63 + 1 / 61)
    assert scores[20] == pytest.approx(1 / 62)
    assert scores[40] == pytest.approx(1 / 63)
    assert rrf_fuse([a, b], k=60) == [10, 30, 20, 40]
    assert rrf_fuse([a, b], k=60, depth=2) == [10, 30]


def test_rrf_ties_are_deterministic():
    # 1 and 2 swap places in the two lists, so they tie on score and best rank
    assert rrf_fuse([[1, 2], [2, 1]]) == [1, 2]
    assert rrf_fuse([[2, 1], [1, 2]]) == [1, 2]


def test_percentile():
    assert percentile([1, 2, 3, 4], 50) == 2.5
    assert percentile([5], 95) == 5
