"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_probabilities_sum_to_one():
    raise NotImplementedError


def test_invalid_input_is_rejected():
    raise NotImplementedError
