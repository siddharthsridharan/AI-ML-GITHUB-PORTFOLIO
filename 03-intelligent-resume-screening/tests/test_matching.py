"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_scores_keep_resume_order():
    raise NotImplementedError


def test_matchers_share_one_interface():
    raise NotImplementedError
