"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_only_approved_leads_are_exported():
    raise NotImplementedError


def test_spreadsheet_formulas_are_escaped():
    raise NotImplementedError
