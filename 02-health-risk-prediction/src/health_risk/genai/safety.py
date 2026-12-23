"""Keep the explainer within its educational scope.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any


def check_question(question: str) -> list[str]:
    """Flag requests for diagnosis, treatment or urgent help."""
    raise NotImplementedError("check_question is planned for Milestone D")


def check_answer(answer: str, passages: list[dict[str, Any]]) -> list[str]:
    """Flag missing citations and medical advice."""
    raise NotImplementedError("check_answer is planned for Milestone D")
