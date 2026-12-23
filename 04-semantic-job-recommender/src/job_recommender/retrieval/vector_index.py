"""Store and search embedding vectors.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np


def save_index(vectors: np.ndarray, job_ids: list[str], path: Path) -> Path:
    """Save vectors with their job IDs."""
    raise NotImplementedError("save_index is planned for Milestone C")


def search_index(query_vector: np.ndarray, path: Path, limit: int) -> list[tuple[str, float]]:
    """Return the nearest job IDs and scores."""
    raise NotImplementedError("search_index is planned for Milestone C")
