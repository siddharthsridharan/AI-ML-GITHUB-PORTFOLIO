"""Explain model outputs in plain language.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any


def explain_result(prediction: dict[str, Any], factors: dict[str, float]) -> str:
    """Return a grounded explanation of an existing prediction."""
    raise NotImplementedError("explain_result is planned for Milestone D")
