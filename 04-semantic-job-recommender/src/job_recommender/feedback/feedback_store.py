"""Save feedback without personal details.

Status: not implemented (Milestone D).
"""

from __future__ import annotations


def save_feedback(session_id: str, job_id: str, relevant: bool) -> None:
    """Save one feedback event."""
    raise NotImplementedError("save_feedback is planned for Milestone D")


def load_feedback(session_id: str) -> dict[str, int]:
    """Return feedback for an anonymous session."""
    raise NotImplementedError("load_feedback is planned for Milestone D")
