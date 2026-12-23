"""Save and load models with their metadata.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def save_model(model: Any, metadata: dict[str, Any], directory: Path) -> Path:
    """Save a model with its settings and measured metrics."""
    raise NotImplementedError("save_model is planned for Milestone B")


def load_model(directory: Path) -> tuple[Any, dict[str, Any]]:
    """Load a trusted local model and its metadata."""
    raise NotImplementedError("load_model is planned for Milestone B")
