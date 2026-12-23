"""Run the full parse, match and rank workflow.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path

from resume_screening.schemas import JobDescription, MatchResult


def run_pipeline(resume_paths: list[Path], job: JobDescription) -> list[MatchResult]:
    """Parse resumes and return an explained ranking."""
    raise NotImplementedError("run_pipeline is planned for Milestone C")
