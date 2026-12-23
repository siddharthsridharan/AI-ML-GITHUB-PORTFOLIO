"""Build features for duplicate matching.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def pair_features(first: CompanyRecord, second: CompanyRecord) -> dict[str, float]:
    """Return name, location and website similarities."""
    raise NotImplementedError("pair_features is planned for Milestone C")
