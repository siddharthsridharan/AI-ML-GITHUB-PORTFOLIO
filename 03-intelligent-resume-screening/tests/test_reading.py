"""Tests for reading files and removing personal details."""

import io

import pytest
from pypdf import PdfReader, PdfWriter

from resume_screening.errors import ScreeningError
from resume_screening.reading.files import read_resume
from resume_screening.reading.redaction import redact


def read(content):
    return read_resume(content, max_size_mb=1, max_pages=2)


def pdf_pages(source, count=1, password=None):
    writer = PdfWriter()
    for _ in range(count):
        writer.add_page(PdfReader(io.BytesIO(source)).pages[0])
    if password:
        writer.encrypt(password)
    output = io.BytesIO()
    writer.write(output)
    return output.getvalue()


def test_pdf_text_is_read(make_pdf):
    assert read(make_pdf("Built reports with Python.")) == "Built reports with Python."


def test_word_paragraphs_and_tables_are_read(make_docx):
    text = read(make_docx("Built reports.", row=("SQL", "Two projects")))
    assert text == "Built reports.\nSQL | Two projects"


def test_unusable_files_are_refused(make_pdf):
    good = make_pdf("Text")
    cases = {
        "PDF or Word": b"plain text",
        "damaged": b"PK\x03\x04 broken",
        "scanned": make_pdf(""),
        "larger than": b"%PDF-" + b"0" * (1024 * 1024),
        "more than 2 pages": pdf_pages(good, 3),
        "password": pdf_pages(good, password="secret"),
    }
    for message, content in cases.items():
        with pytest.raises(ScreeningError, match=message):
            read(content)


def test_personal_details_are_removed():
    text = (
        "Name: Example Person\nDate of Birth: 1 Jan 2000\nGender - Any\n"
        "Mail person@example.com or call +91 98765 43210, github.com/example\n"
        "Built 3 reports in 2024 with Python."
    )
    cleaned, count = redact(text)
    assert count == 6
    for detail in ("Example Person", "2000", "Gender", "@", "98765", "github.com"):
        assert detail not in cleaned
    assert "Built 3 reports in 2024 with Python." in cleaned


@pytest.mark.parametrize(
    "text", ["Managed 1200 records from 2021-2024.", "Named the project.", "Addressed defects."]
)
def test_ordinary_text_is_kept(text):
    assert redact(text) == (text, 0)
