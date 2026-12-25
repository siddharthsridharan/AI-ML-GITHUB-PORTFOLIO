"""Create an Excel file of approved leads."""

from __future__ import annotations

import io
from typing import Any

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

from leadgen.errors import ReviewError

HEADERS = (
    "Company",
    "Website",
    "Record type",
    "Service",
    "Service evidence",
    "Office",
    "Office evidence",
    "Approved by",
    "Approved at",
)


def safe_cell(value: str) -> str:
    """Stop Excel from running text that looks like a formula."""
    return f"'{value}" if value.lstrip().startswith(("=", "+", "-", "@")) else value


def _evidence(lead: dict[str, Any], field: str) -> tuple[str, str]:
    found = [finding for finding in lead["findings"] if finding["field"] == field]
    quotes = "\n".join(f"{finding['quote']} [{finding['source_id']}]" for finding in found)
    return found[0]["value"], quotes


def build_workbook(leads: list[dict[str, Any]]) -> bytes:
    """Return an Excel file, refusing any lead a person has not approved."""
    if not leads:
        raise ReviewError("No approved leads to export")
    if any(lead["status"] != "approved" for lead in leads):
        raise ReviewError("Only approved leads can be exported")
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Approved leads"
    sheet.append(HEADERS)
    for lead in leads:
        company = lead["company"]
        row = (
            company["name"],
            company["website"],
            company["origin"].replace("_", " "),
            *_evidence(lead, "service"),
            *_evidence(lead, "location"),
            lead["reviewer"],
            lead["decided_at"],
        )
        sheet.append([safe_cell(value) for value in row])
    for cell in sheet[1]:
        cell.font = Font(bold=True)
    for column in sheet.columns:
        sheet.column_dimensions[column[0].column_letter].width = 28
        for cell in column:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    sheet.freeze_panes = "A2"
    output = io.BytesIO()
    workbook.save(output)
    return output.getvalue()
