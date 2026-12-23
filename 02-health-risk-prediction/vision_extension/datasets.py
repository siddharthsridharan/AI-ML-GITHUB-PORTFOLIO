"""Load the licensed image dataset for the separate experiment.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def load_image_splits(data_dir: Path, seed: int) -> dict[str, Any]:
    """Return patient-separated train, validation and test sets."""
    raise NotImplementedError("load_image_splits is planned for Milestone C")
