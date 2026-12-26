"""API tests."""

import io

import pytest

from api.main import create_app


def test_health(client):
    body = client.get("/api/health").get_json()
    assert body["status"] == "ok"
    assert body["model_ready"] is True


def test_summary_has_only_aggregates(client):
    body = client.get("/api/analytics/summary").get_json()
    assert body["students"] == sum(body["final_grade_counts"].values()) == 120


def test_compare_and_importance(client):
    assert len(client.get("/api/models/compare").get_json()["models"]) == 4
    body = client.get("/api/models/importance").get_json()
    assert set(body["feature_importance"]) == {"G1", "failures"}


def test_export_is_csv(client):
    response = client.get("/api/reports/export")
    assert response.mimetype == "text/csv"
    assert len(response.text.strip().splitlines()) == 5


def test_predict(client):
    response = client.post("/api/predict", json={"first_grade": 5, "failures": 1})
    assert response.status_code == 200
    assert response.get_json()["suggest_check_in"] is True


@pytest.mark.parametrize(
    "payload",
    [{}, {"first_grade": 21, "failures": 0}, {"first_grade": 9, "failures": 0, "G3": 8}],
)
def test_invalid_input_is_rejected(client, payload):
    assert client.post("/api/predict", json=payload).status_code == 422


@pytest.mark.parametrize(("failures", "allowed"), [(0, True), (3, True), (4, False)])
def test_upload_and_prediction_allow_the_same_failures(client, failures, allowed):
    upload = {"file": (io.BytesIO(f"G1;failures;G3\n9;{failures};10\n".encode()), "a.csv")}
    assert client.post("/api/data/validate", data=upload).get_json()["valid"] is allowed
    response = client.post("/api/predict", json={"first_grade": 9, "failures": failures})
    assert response.status_code == (200 if allowed else 422)


def test_validate_upload(client):
    good = {"file": (io.BytesIO(b"G1;failures;G3\n9;0;10\n"), "a.csv")}
    assert client.post("/api/data/validate", data=good).get_json()["valid"] is True
    bad = {"file": (io.BytesIO(b"G1;failures;G3\n30;0;10\n"), "a.csv")}
    assert client.post("/api/data/validate", data=bad).get_json()["valid"] is False
    assert client.post("/api/data/validate").status_code == 400


def test_untrained_project_returns_503(tmp_path):
    client = create_app(tmp_path, tmp_path / "missing.json").test_client()
    assert client.get("/api/health").get_json()["model_ready"] is False
    assert client.get("/api/models/compare").status_code == 503
    assert client.post("/api/predict", json={"first_grade": 9, "failures": 0}).status_code == 503
