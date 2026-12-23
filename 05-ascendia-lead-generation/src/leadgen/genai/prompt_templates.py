"""Prompts for the optional company summary.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from leadgen.schemas import CompanyRecord


def build_summary_prompt(company: CompanyRecord) -> str:
    """Build a prompt from supplied company fields, excluding contacts."""
    raise NotImplementedError("build_summary_prompt is planned for Milestone D")
