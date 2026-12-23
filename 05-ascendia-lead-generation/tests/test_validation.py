"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_invalid_email_format_is_reported():
    raise NotImplementedError


def test_phone_uses_international_format():
    raise NotImplementedError
