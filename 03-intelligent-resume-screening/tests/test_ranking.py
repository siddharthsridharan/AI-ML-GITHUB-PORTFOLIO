"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_no_candidate_is_dropped():
    raise NotImplementedError


def test_explanations_use_extracted_evidence():
    raise NotImplementedError
