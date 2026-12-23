"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_calibrated_probabilities_are_in_range():
    raise NotImplementedError


def test_threshold_meets_recall_target_on_validation():
    raise NotImplementedError
