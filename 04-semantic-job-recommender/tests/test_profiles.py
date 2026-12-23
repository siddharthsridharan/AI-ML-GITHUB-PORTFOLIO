"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_query_includes_skills_and_titles():
    raise NotImplementedError


def test_empty_profile_is_handled():
    raise NotImplementedError
