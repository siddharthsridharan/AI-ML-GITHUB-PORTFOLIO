"""API tests."""

import pytest


def test_health_and_skills(client):
    assert client.get("/api/health").get_json()["status"] == "ok"
    assert {"id": "sql", "label": "SQL"} in client.get("/api/skills").get_json()["skills"]


def test_recommend(client):
    body = {"skills": ["python", "sql"], "limit": 2}
    results = client.post("/api/jobs/recommend", json=body).get_json()["recommendations"]
    assert len(results) == 2
    assert results[0]["job"]["title"] == "Junior Data Analyst"


@pytest.mark.parametrize(
    "body",
    [{}, {"skills": ["juggling"]}, {"skills": ["sql"], "limit": 0}, {"skills": [], "email": "x"}],
)
def test_invalid_profile_is_rejected(client, body):
    response = client.post("/api/jobs/recommend", json=body)
    assert response.status_code == 422
    assert isinstance(response.get_json()["detail"], str)


def test_gap_and_practice(client):
    gap = client.post("/api/skills/gap", json={"skills": ["sql"], "job_id": "J02"}).get_json()
    assert gap == {"matching": ["sql"], "missing": ["react", "flask"]}
    task = client.post("/api/ai/learning-plan", json={"skill": "react"}).get_json()
    assert task["source"] == "Built-in task"


def test_saved_jobs(client):
    assert client.get("/api/jobs/saved").get_json()["jobs"] == []
    for _ in range(2):
        assert client.post("/api/jobs/saved", json={"job_id": "J02"}).status_code == 201
    assert [j["id"] for j in client.get("/api/jobs/saved").get_json()["jobs"]] == ["J02"]
    assert client.delete("/api/jobs/saved/J02").status_code == 204
    assert client.get("/api/jobs/saved").get_json()["jobs"] == []


def test_missing_job_is_reported(client):
    assert client.get("/api/jobs/J99").status_code == 404
    assert client.post("/api/jobs/saved", json={"job_id": "J99"}).status_code == 404
