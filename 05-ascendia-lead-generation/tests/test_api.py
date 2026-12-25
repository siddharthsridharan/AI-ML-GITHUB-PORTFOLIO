"""API tests for the whole review process."""

import io

import pytest
from conftest import BRIEF
from openpyxl import load_workbook

REVIEWER = {"reviewer": "SR"}


def test_health_and_options(client):
    assert client.get("/api/health").get_json()["status"] == "ok"
    assert BRIEF["service"] in client.get("/api/research/options").get_json()["services"]


def test_run_counts(client, run_id):
    counts = client.get(f"/api/research/{run_id}").get_json()["counts"]
    assert counts == {
        "awaiting_review": 1,
        "conflict": 1,
        "duplicate": 1,
        "insufficient_evidence": 2,
    }


def test_conflict_shows_both_quotes(client, run_id):
    body = client.get(f"/api/leads/{run_id}-A04/evidence").get_json()
    quotes = [f["quote"] for f in body["findings"] if f["field"] == "location"]
    assert len(quotes) == 2


def test_approve_then_export(client, run_id):
    export = f"/api/leads/export?run_id={run_id}"
    assert client.get(export).status_code == 409
    assert client.post(f"/api/leads/{run_id}-A04/approve", json=REVIEWER).status_code == 409
    assert client.post(f"/api/leads/{run_id}-A01/approve", json=REVIEWER).status_code == 200
    response = client.get(export)
    assert response.status_code == 200
    assert load_workbook(io.BytesIO(response.data)).active.max_row == 2


@pytest.mark.parametrize("reviewer", ["", "   "])
def test_decision_needs_a_reviewer(client, run_id, reviewer):
    url = f"/api/leads/{run_id}-A01/approve"
    assert client.post(url, json={"reviewer": reviewer}).status_code == 422


def test_own_companies_can_be_supplied(client):
    company = {
        "id": "B1",
        "name": "Example Works",
        "origin": "supplied_by_user",
        "sources": [{"id": "S1", "text": "We offer civil works. Our office is in Chennai."}],
    }
    brief = {"service": "civil engineering", "country": "India", "companies": [company]}
    response = client.post("/api/research/start", json=brief)
    assert response.get_json()["counts"] == {"awaiting_review": 1}
    company["ceo_email"] = "person@example.com"
    assert client.post("/api/research/start", json=brief).status_code == 422


@pytest.mark.parametrize(
    ("path", "status"),
    [
        ("/api/research/missing", 404),
        ("/api/leads", 422),
        ("/api/leads?run_id=missing", 404),
        ("/api/leads/missing/evidence", 404),
    ],
)
def test_errors_are_clear(client, path, status):
    response = client.get(path)
    assert response.status_code == status
    assert response.get_json()["detail"]
