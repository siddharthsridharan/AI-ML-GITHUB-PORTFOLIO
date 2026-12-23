"""Measure recommendation quality.

Status: not implemented (Milestone B).
"""

from __future__ import annotations


def recall_at_k(relevance: list[int], total_relevant: int, k: int) -> float:
    """Return the share of all relevant jobs found in the top K."""
    raise NotImplementedError("recall_at_k is planned for Milestone B")


def ndcg_at_k(relevance: list[int], k: int) -> float:
    """Return ranking quality using graded relevance."""
    raise NotImplementedError("ndcg_at_k is planned for Milestone B")
