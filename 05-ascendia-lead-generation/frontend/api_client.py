"""Small HTTP client, so the dashboard uses the same code path as API users."""

from __future__ import annotations

import os
from typing import Any

import httpx
import streamlit as st

API_BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:8000")


def request(method: str, path: str, **kwargs: Any) -> httpx.Response:
    """Call the API. Show a helpful message and stop the page if the call fails."""
    try:
        response = httpx.request(method, f"{API_BASE_URL}{path}", timeout=30, **kwargs)
        response.raise_for_status()
    except httpx.HTTPStatusError as exc:
        body = exc.response
        is_json = body.headers.get("content-type", "").startswith("application/json")
        st.error(body.json().get("detail") if is_json else f"API error {body.status_code}")
        st.stop()
    except httpx.HTTPError:
        st.error("The API is not reachable. Run: flask --app api.main run --port 8000")
        st.stop()
    return response


def get(path: str) -> dict[str, Any]:
    """GET an API path and return its JSON body."""
    return request("GET", path).json()


def post(path: str, payload: dict[str, Any]) -> dict[str, Any]:
    """POST JSON to an API path and return its JSON body."""
    return request("POST", path, json=payload).json()
