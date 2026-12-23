"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_skill_aliases_map_to_one_name():
    raise NotImplementedError


def test_personal_details_are_redacted():
    raise NotImplementedError


def test_unclear_experience_returns_none():
    raise NotImplementedError
