"""Evaluate the CNN for the separate experiment.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path


def evaluate(model_path: Path, data_dir: Path) -> dict[str, float]:
    """Return measured metrics on the held-out test set."""
    raise NotImplementedError("evaluate is planned for Milestone C")
