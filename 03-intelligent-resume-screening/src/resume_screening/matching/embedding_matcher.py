"""Sentence-embedding similarity.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

import numpy as np


def score_embeddings(job_text: str, resume_texts: list[str], model_name: str) -> np.ndarray:
    """Return one semantic score per resume."""
    raise NotImplementedError("score_embeddings is planned for Milestone C")
