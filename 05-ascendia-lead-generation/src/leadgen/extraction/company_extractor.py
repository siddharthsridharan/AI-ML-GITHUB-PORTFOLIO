"""Extract company fields from permitted text.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def extract_company(text: str, source: str) -> CompanyRecord:
    """Extract fields and leave missing values empty."""
    raise NotImplementedError("extract_company is planned for Milestone B")
