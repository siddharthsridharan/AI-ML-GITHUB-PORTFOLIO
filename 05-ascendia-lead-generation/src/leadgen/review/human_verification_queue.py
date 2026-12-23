"""Manage human review.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from leadgen.schemas import Lead


def needs_review(lead: Lead, threshold: float) -> bool:
    """Return True for uncertain or incomplete leads."""
    raise NotImplementedError("needs_review is planned for Milestone D")


def record_decision(lead: Lead, approved: bool, reviewer_id: str) -> Lead:
    """Record a person's decision."""
    raise NotImplementedError("record_decision is planned for Milestone D")
