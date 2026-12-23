"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_missing_columns_are_reported():
    raise NotImplementedError


def test_impossible_values_are_reported():
    raise NotImplementedError


def test_splits_do_not_overlap():
    raise NotImplementedError
