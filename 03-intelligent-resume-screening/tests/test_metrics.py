"""Tests for the evaluation metrics."""

import pytest

from resume_screening.evaluation.metrics import precision_at_k, recall_at_k


def test_known_example():
    ranked, relevant = ["a", "b", "c", "d"], {"a", "c", "d", "e"}
    assert precision_at_k(ranked, relevant, 3) == pytest.approx(2 / 3)
    assert recall_at_k(ranked, relevant, 3) == 0.5


def test_invalid_input_is_refused():
    with pytest.raises(ValueError):
        precision_at_k([], set(), 0)
    with pytest.raises(ValueError):
        recall_at_k(["a"], set(), 1)
