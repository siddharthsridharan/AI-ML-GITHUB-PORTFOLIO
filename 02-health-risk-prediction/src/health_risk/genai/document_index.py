"""Index approved health information sources.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def build_index(sources_file: Path, output: Path) -> Path:
    """Build a search index from approved sources only."""
    raise NotImplementedError("build_index is planned for Milestone D")


def search(query: str, index_path: Path, limit: int) -> list[dict[str, Any]]:
    """Return matching passages with source details."""
    raise NotImplementedError("search is planned for Milestone D")
