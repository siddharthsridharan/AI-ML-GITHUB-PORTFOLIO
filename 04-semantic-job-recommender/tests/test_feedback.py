"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_feedback_changes_later_rankings():
    raise NotImplementedError


def test_no_personal_details_are_stored():
    raise NotImplementedError
