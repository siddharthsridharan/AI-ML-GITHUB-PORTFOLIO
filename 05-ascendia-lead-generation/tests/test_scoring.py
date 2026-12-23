"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_scores_stay_between_zero_and_one():
    raise NotImplementedError


def test_missing_fields_lower_completeness():
    raise NotImplementedError
