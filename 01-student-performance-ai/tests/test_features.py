"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_preprocessor_handles_unknown_categories():
    raise NotImplementedError


def test_final_grade_is_never_a_feature():
    raise NotImplementedError
