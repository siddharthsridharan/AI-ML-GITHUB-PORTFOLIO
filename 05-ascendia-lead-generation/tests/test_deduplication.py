"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_same_company_is_grouped():
    raise NotImplementedError


def test_different_companies_stay_separate():
    raise NotImplementedError
