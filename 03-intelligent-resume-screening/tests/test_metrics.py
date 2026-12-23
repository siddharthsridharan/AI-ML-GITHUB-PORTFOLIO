"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_precision_at_k_known_example():
    raise NotImplementedError


def test_recall_at_k_known_example():
    raise NotImplementedError


def test_ndcg_at_k_perfect_ranking():
    raise NotImplementedError
