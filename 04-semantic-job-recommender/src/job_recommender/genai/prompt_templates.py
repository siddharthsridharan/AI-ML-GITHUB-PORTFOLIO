"""Prompts for the optional career assistant.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from job_recommender.schemas import Job, UserProfile


def build_match_prompt(profile: UserProfile, job: Job) -> str:
    """Build a prompt that requires citations to job fields."""
    raise NotImplementedError("build_match_prompt is planned for Milestone D")
