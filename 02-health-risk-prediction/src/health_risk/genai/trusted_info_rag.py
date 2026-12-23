"""Answer general health questions from approved sources.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def answer_question(question: str, index_path: Path) -> dict[str, Any]:
    """Return a cited answer, or decline when sources do not support one."""
    raise NotImplementedError("answer_question is planned for Milestone D")
