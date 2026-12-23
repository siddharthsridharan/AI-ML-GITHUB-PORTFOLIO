"""API tests. Update UNBUILT as each endpoint is implemented."""

import pytest
from fastapi.testclient import TestClient

from api.main import app


@pytest.fixture
def client():
    return TestClient(app)


UNBUILT = [
    ("post", "/api/risk", {"condition": "heart_disease", "features": {"example": 1}}),
    ("post", "/api/explain", {"condition": "heart_disease", "features": {"example": 1}}),
    ("post", "/api/info", {"question": "Example question"}),
]


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.parametrize(("method", "path", "payload"), UNBUILT)
def test_unbuilt_endpoints_return_501(client, method, path, payload):
    kwargs = {} if payload is None else {"json": payload}
    response = getattr(client, method)(path, **kwargs)
    assert response.status_code == 501
