"""Measure recommendations against jobs that a person marked as relevant."""

from __future__ import annotations


def precision_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Return the share of the first K places filled by relevant jobs."""
    if k < 1:
        raise ValueError("k must be at least 1")
    return len(set(ranked[:k]) & relevant) / k
