"""Optional LLM extraction with schema checks.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from resume_screening.schemas import ParsedResume


def extract_resume(redacted_text: str) -> ParsedResume:
    """Return validated fields that are supported by the source text."""
    raise NotImplementedError("extract_resume is planned for Milestone D")
