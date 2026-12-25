"""Save and load the trained model with its metadata."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib


def save_model(model: Any, metadata: dict[str, Any], directory: Path) -> Path:
    """Save the model and a readable description of how it was made."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "model.joblib"
    joblib.dump(model, path)
    (directory / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return path


def load_model(directory: Path) -> tuple[Any, dict[str, Any]]:
    """Load a model made on this computer. Never load a joblib file from an unknown source."""
    path = directory / "model.joblib"
    if not path.is_file():
        raise FileNotFoundError("No trained model found. Run: python scripts/train.py")
    metadata = json.loads((directory / "metadata.json").read_text(encoding="utf-8"))
    return joblib.load(path), metadata
