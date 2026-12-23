"""Record human review decisions.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from typing import Any


def record_review(resume_id: str, job_id: str, reviewer_id: str, notes: str) -> dict[str, Any]:
    """Save a reviewer's decision and reason."""
    raise NotImplementedError("record_review is planned for Milestone D")
