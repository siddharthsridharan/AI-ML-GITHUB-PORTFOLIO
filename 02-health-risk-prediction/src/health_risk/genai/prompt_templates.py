"""Prompts for the health information explainer.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any


def build_rag_prompt(question: str, passages: list[dict[str, Any]]) -> str:
    """Build a prompt that requires citations to the passages."""
    raise NotImplementedError("build_rag_prompt is planned for Milestone D")
