"""Check generated text against the job posting.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from job_recommender.schemas import Job


def find_unsupported_claims(summary: str, job: Job) -> list[str]:
    """Report requirements that are not in the posting."""
    raise NotImplementedError("find_unsupported_claims is planned for Milestone D")
