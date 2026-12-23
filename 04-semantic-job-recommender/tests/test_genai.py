"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_summary_cites_job_fields():
    raise NotImplementedError


def test_invented_requirements_are_flagged():
    raise NotImplementedError
