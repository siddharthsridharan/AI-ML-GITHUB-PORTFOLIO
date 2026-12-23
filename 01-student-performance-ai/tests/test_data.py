"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_schema_reports_missing_columns():
    raise NotImplementedError


def test_target_uses_documented_thresholds():
    raise NotImplementedError


def test_splits_do_not_overlap():
    raise NotImplementedError
