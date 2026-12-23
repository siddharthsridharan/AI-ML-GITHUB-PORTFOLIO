"""Build features for each resume and job pair.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from resume_screening.schemas import JobDescription, ParsedResume


def build_match_features(resume: ParsedResume, job: JobDescription) -> dict[str, float]:
    """Return job-related match features."""
    raise NotImplementedError("build_match_features is planned for Milestone C")
