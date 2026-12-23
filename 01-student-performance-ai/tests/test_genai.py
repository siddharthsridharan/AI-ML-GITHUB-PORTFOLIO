"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_explanation_uses_only_supplied_factors():
    raise NotImplementedError


def test_app_works_without_llm():
    raise NotImplementedError
