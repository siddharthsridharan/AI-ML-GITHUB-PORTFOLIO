"""Predict a company's industry.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def classify_by_keywords(text: str, taxonomy: dict[str, Any]) -> str | None:
    """Return the keyword baseline's industry, or None."""
    raise NotImplementedError("classify_by_keywords is planned for Milestone B")


def classify_industry(text: str, model_dir: Path) -> tuple[str, float]:
    """Return the trained model's industry and confidence."""
    raise NotImplementedError("classify_industry is planned for Milestone B")
