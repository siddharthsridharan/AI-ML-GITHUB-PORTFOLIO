"""Tests for the Excel export."""

import io

import pytest
from openpyxl import load_workbook

from leadgen.errors import ReviewError
from leadgen.export.excel_export import build_workbook, safe_cell


def as_row(lead, status="approved"):
    decision = {"status": status, "reviewer": "SR", "decided_at": "2026-01-01"}
    return lead.model_dump(mode="json") | decision


def test_workbook_contains_evidence(leads):
    sheet = load_workbook(io.BytesIO(build_workbook([as_row(leads["A01"])]))).active
    row = [cell.value for cell in sheet[2]]
    assert sheet.max_row == 2
    assert row[0] == "Harbourline Structures Ltd"
    assert row[2] == "fictional sample"
    assert "Our office is in Leeds, United Kingdom. [A01-S2]" in row


def test_unapproved_or_empty_export_is_refused(leads):
    with pytest.raises(ReviewError):
        build_workbook([as_row(leads["A01"], "awaiting_review")])
    with pytest.raises(ReviewError):
        build_workbook([])


@pytest.mark.parametrize("value", ["=1+1", "+1", "-1", "@SUM(A1)", " =1"])
def test_formulas_become_text(value):
    assert safe_cell(value) == f"'{value}"
