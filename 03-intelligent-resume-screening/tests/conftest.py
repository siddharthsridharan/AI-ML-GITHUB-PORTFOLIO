"""Shared fixtures. All resumes in the tests are fictional."""

import io

import pytest
from docx import Document

from api.main import create_app
from resume_screening.data import load_sample, load_skills


@pytest.fixture(scope="session")
def skills():
    return load_skills()


@pytest.fixture
def job():
    return load_sample()[0]


@pytest.fixture
def client():
    return create_app().test_client()


@pytest.fixture
def make_docx():
    """Build a Word file with paragraphs and an optional table row."""

    def build(*lines, row=()):
        document = Document()
        for line in lines:
            document.add_paragraph(line)
        if row:
            table = document.add_table(rows=1, cols=len(row))
            for cell, text in zip(table.rows[0].cells, row, strict=True):
                cell.text = text
        output = io.BytesIO()
        document.save(output)
        return output.getvalue()

    return build


@pytest.fixture
def make_pdf():
    """Build a small one-page PDF by hand."""

    def build(text):
        stream = f"BT /F1 12 Tf 72 720 Td ({text}) Tj ET".encode() if text else b""
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
            b"/Resources << /Font << /F1 5 0 R >> >> >>",
            b"<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream),
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        ]
        content, offsets = b"%PDF-1.4\n", []
        for number, body in enumerate(objects, 1):
            offsets.append(len(content))
            content += b"%d 0 obj\n%s\nendobj\n" % (number, body)
        start = len(content)
        content += b"xref\n0 6\n0000000000 65535 f \n"
        content += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
        return content + b"trailer << /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF" % start

    return build
