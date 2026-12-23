"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_pdf_text_is_extracted():
    raise NotImplementedError


def test_docx_text_is_extracted():
    raise NotImplementedError


def test_unsupported_file_is_rejected():
    raise NotImplementedError
