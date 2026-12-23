"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_missing_fields_stay_empty():
    raise NotImplementedError


def test_unlisted_source_is_blocked():
    raise NotImplementedError
