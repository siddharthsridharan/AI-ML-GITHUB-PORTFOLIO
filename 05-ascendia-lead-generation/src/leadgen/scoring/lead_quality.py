"""Score lead completeness and confidence.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from leadgen.schemas import Lead


def completeness_score(lead: Lead, weights: dict[str, float]) -> float:
    """Score how many useful fields are present."""
    raise NotImplementedError("completeness_score is planned for Milestone C")


def confidence_score(lead: Lead) -> float:
    """Score how well the available evidence supports the record."""
    raise NotImplementedError("confidence_score is planned for Milestone C")
