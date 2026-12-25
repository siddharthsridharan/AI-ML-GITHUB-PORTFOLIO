"""API tests."""

import csv
import io

import pytest
from openpyxl import load_workbook

REVIEW = {
    "id": "P01",
    "similarity": 0.5,
    "mentioned": ["Python"],
    "decision": "shortlist",
    "reviewer": "SR",
    "reason": "=Built reports",
}


def upload(client, content):
    return client.post("/api/resumes/upload", data={"file": (io.BytesIO(content), "x.pdf")})


def test_health(client):
    assert client.get("/api/health").get_json()["status"] == "ok"


def test_sample_can_be_ranked(client):
    results = client.post("/api/resumes/match", json=client.get("/api/sample").get_json())
    assert len(results.get_json()["results"]) == 5


def test_upload_removes_contact_details(client, make_docx):
    body = upload(client, make_docx("person@example.com", "Built reports.")).get_json()
    assert body == {"text": "[removed]\nBuilt reports.", "details_removed": 1}


def test_bad_uploads_are_refused(client):
    assert upload(client, b"text").status_code == 422
    assert client.post("/api/resumes/upload").status_code == 422
    assert upload(client, b"0" * 7 * 1024 * 1024).status_code == 413


def test_invalid_match_is_refused_without_repeating_text(client):
    body = client.get("/api/sample").get_json()
    body["resumes"][0] = {"id": "Private Name", "text": "x"}
    response = client.post("/api/resumes/match", json=body)
    assert response.status_code == 422
    assert "Private Name" not in response.text


def test_export_excel_and_csv(client):
    response = client.post("/api/resumes/export", json={"reviews": [REVIEW]})
    sheet = load_workbook(io.BytesIO(response.data)).active
    assert [cell.value for cell in sheet[2]][5:] == ["shortlist", "SR", "'=Built reports"]
    response = client.post("/api/resumes/export", json={"reviews": [REVIEW], "format": "csv"})
    rows = list(csv.reader(io.StringIO(response.data.decode("utf-8-sig"))))
    assert rows[1][0] == "P01"


@pytest.mark.parametrize("change", [{"reviewer": " "}, {"reason": ""}, {"decision": "auto_reject"}])
def test_decision_needs_a_person_and_a_reason(client, change):
    response = client.post("/api/resumes/export", json={"reviews": [REVIEW | change]})
    assert response.status_code == 422
