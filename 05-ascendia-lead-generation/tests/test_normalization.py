"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_legal_suffixes_are_standardized():
    raise NotImplementedError


def test_original_name_is_kept():
    raise NotImplementedError
