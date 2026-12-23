"""API tests. Update UNBUILT as each endpoint is implemented."""

import pytest

from api.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


UNBUILT = [
    ("post", "/api/resumes", None),
    ("post", "/api/ranking", None),
    ("get", "/api/reviews", None),
    ("post", "/api/reviews", None),
]


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


@pytest.mark.parametrize(("method", "path", "payload"), UNBUILT)
def test_unbuilt_endpoints_return_501(client, method, path, payload):
    kwargs = {} if payload is None else {"json": payload}
    response = getattr(client, method)(path, **kwargs)
    assert response.status_code == 501
