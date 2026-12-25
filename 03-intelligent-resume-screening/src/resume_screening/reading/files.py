"""Read text from PDF and Word files without saving them."""

from __future__ import annotations

import io
import zipfile
from collections.abc import Iterator

from docx import Document
from docx.table import Table
from pypdf import PdfReader

from resume_screening.errors import ScreeningError

MAX_UNPACKED_BYTES = 50 * 1024 * 1024
MAX_CHARACTERS = 50_000


def read_pdf(content: bytes, max_pages: int) -> str:
    """Return the text of a PDF."""
    reader = PdfReader(io.BytesIO(content))
    if reader.is_encrypted:
        raise ScreeningError("This PDF is password protected")
    if len(reader.pages) > max_pages:
        raise ScreeningError(f"This PDF has more than {max_pages} pages")
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def _blocks(document) -> Iterator[str]:
    """Yield paragraphs and table rows in the order they appear."""
    for block in document.iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                yield " | ".join(dict.fromkeys(cell.text.strip() for cell in row.cells))
        else:
            yield block.text


def read_docx(content: bytes) -> str:
    """Return the text of a Word document, including tables."""
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        if sum(item.file_size for item in archive.infolist()) > MAX_UNPACKED_BYTES:
            raise ScreeningError("This Word file is too large when unpacked")
    return "\n".join(_blocks(Document(io.BytesIO(content))))


def read_resume(content: bytes, max_size_mb: int, max_pages: int) -> str:
    """Read a file by its real type, not its name."""
    if len(content) > max_size_mb * 1024 * 1024:
        raise ScreeningError(f"The file is larger than {max_size_mb} MB")
    is_pdf, is_zip = content.startswith(b"%PDF-"), content.startswith(b"PK\x03\x04")
    if not (is_pdf or is_zip):
        raise ScreeningError("Use a PDF or Word (.docx) file")
    try:
        text = read_pdf(content, max_pages) if is_pdf else read_docx(content)
    except ScreeningError:
        raise
    except Exception as exc:  # Damaged files make the readers fail in many different ways.
        raise ScreeningError("The file is damaged or could not be read") from exc
    text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    if not text:
        raise ScreeningError("No text found. The file may be a scanned image")
    if len(text) > MAX_CHARACTERS:
        raise ScreeningError("The file contains too much text for a resume")
    return text
