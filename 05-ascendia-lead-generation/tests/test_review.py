"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_low_confidence_lead_needs_review():
    raise NotImplementedError


def test_decision_changes_status():
    raise NotImplementedError
