"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_invalid_schema_is_rejected():
    raise NotImplementedError


def test_unsupported_values_are_flagged():
    raise NotImplementedError
