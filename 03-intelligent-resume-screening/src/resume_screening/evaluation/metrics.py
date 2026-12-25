"""Measure rankings against resumes that a person marked as relevant."""

from __future__ import annotations


def precision_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Return the share of the first K places filled by relevant resumes."""
    if k < 1:
        raise ValueError("k must be at least 1")
    return len(set(ranked[:k]) & relevant) / k


def recall_at_k(ranked: list[str], relevant: set[str], k: int) -> float:
    """Return the share of all relevant resumes found in the first K places."""
    if k < 1 or not relevant:
        raise ValueError("k must be at least 1 and at least one resume must be relevant")
    return len(set(ranked[:k]) & relevant) / len(relevant)
