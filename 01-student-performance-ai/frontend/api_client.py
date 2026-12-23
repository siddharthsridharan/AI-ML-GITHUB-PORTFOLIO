"""Small HTTP client, so the dashboard uses the same code path as API users."""

from __future__ import annotations

import os
from typing import Any

import httpx

API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:8000")


def get(path: str) -> dict[str, Any]:
    """GET an API path and return its JSON body."""
    response = httpx.get(f"{API_BASE_URL}{path}", timeout=10)
    response.raise_for_status()
    return response.json()


def post(path: str, payload: dict[str, Any]) -> dict[str, Any]:
    """POST JSON to an API path and return its JSON body."""
    response = httpx.post(f"{API_BASE_URL}{path}", json=payload, timeout=30)
    response.raise_for_status()
    return response.json()
