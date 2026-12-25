"""Tests for the evaluation metric."""

import pytest

from job_recommender.evaluation.metrics import precision_at_k


def test_precision_known_example():
    assert precision_at_k(["a", "b", "c", "d"], {"a", "c", "d"}, 3) == pytest.approx(2 / 3)


def test_empty_places_count_against_precision():
    assert precision_at_k(["a"], {"a"}, 2) == 0.5


def test_k_must_be_positive():
    with pytest.raises(ValueError):
        precision_at_k([], set(), 0)
