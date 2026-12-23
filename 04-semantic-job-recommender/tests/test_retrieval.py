"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_results_are_sorted_by_score():
    raise NotImplementedError


def test_limit_is_respected():
    raise NotImplementedError


def test_index_round_trip():
    raise NotImplementedError
