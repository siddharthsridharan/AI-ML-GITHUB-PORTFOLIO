"""Measure duplicate matching.

Status: not implemented (Milestone C).
"""

from __future__ import annotations


def pair_metrics(actual: set[tuple[int, int]], predicted: set[tuple[int, int]]) -> dict[str, float]:
    """Return pair precision, recall and F1."""
    raise NotImplementedError("pair_metrics is planned for Milestone C")
