"""Shared objects injected into API routes."""

from functools import lru_cache
from typing import Any

from student_performance.config import load_config


@lru_cache
def get_config() -> dict[str, Any]:
    """Load the main configuration once per process."""
    return load_config()
