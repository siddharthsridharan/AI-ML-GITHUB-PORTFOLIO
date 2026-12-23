"""Prompts for the optional explanation.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any


def build_explanation_prompt(prediction: dict[str, Any], factors: dict[str, float]) -> str:
    """Build a prompt from supplied, non-sensitive values only."""
    raise NotImplementedError("build_explanation_prompt is planned for Milestone D")
