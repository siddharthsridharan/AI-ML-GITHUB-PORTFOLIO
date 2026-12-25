"""Export decisions made by a person."""

from __future__ import annotations

import csv
import io

from openpyxl import Workbook
from openpyxl.styles import Font

from resume_screening.schemas import Review

HEADERS = (
    "Resume",
    "Similarity",
    "Mentioned",
    "Unclear",
    "Not found",
    "Decision",
    "Reviewer",
    "Reason",
)


def safe_cell(value: str) -> str:
    """Stop spreadsheet apps from running text that looks like a formula."""
    return f"'{value}" if value.lstrip().startswith(("=", "+", "-", "@")) else value


def _rows(reviews: list[Review]) -> list[list[str | float]]:
    return [
        [
            review.id,
            review.similarity,
            safe_cell(", ".join(review.mentioned)),
            safe_cell(", ".join(review.unclear)),
            safe_cell(", ".join(review.not_found)),
            review.decision.value.replace("_", " "),
            safe_cell(review.reviewer),
            safe_cell(review.reason),
        ]
        for review in reviews
    ]


def to_csv(reviews: list[Review]) -> bytes:
    """Return the reviews as CSV that Excel opens correctly."""
    text = io.StringIO()
    csv.writer(text).writerows([HEADERS, *_rows(reviews)])
    return text.getvalue().encode("utf-8-sig")


def to_excel(reviews: list[Review]) -> bytes:
    """Return the reviews as an Excel file."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Reviews"
    for row in (HEADERS, *_rows(reviews)):
        sheet.append(row)
    for cell in sheet[1]:
        cell.font = Font(bold=True)
        sheet.column_dimensions[cell.column_letter].width = 22
    output = io.BytesIO()
    workbook.save(output)
    return output.getvalue()
