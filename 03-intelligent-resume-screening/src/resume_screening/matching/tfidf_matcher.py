"""TF-IDF and cosine similarity baseline.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from typing import Any

import numpy as np


def score_tfidf(job_text: str, resume_texts: list[str], params: dict[str, Any]) -> np.ndarray:
    """Return one baseline score per resume."""
    raise NotImplementedError("score_tfidf is planned for Milestone B")
