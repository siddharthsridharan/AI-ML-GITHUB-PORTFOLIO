"""Extract listed business contact fields.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from leadgen.schemas import BusinessContact


def extract_contact(text: str) -> BusinessContact:
    """Extract business contact fields from permitted text."""
    raise NotImplementedError("extract_contact is planned for Milestone B")
