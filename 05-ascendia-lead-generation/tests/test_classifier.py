"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_keyword_baseline_known_example():
    raise NotImplementedError


def test_unknown_text_returns_no_keyword_match():
    raise NotImplementedError
