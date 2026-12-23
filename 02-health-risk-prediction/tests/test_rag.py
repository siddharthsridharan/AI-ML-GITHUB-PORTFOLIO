"""Planned tests (Milestone D). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone D")


def test_answers_cite_approved_sources():
    raise NotImplementedError


def test_unsupported_question_is_declined():
    raise NotImplementedError


def test_treatment_advice_is_declined():
    raise NotImplementedError
