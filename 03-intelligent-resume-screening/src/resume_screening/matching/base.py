"""Common interface for all matchers."""

from __future__ import annotations

from typing import Protocol

import numpy as np


class Matcher(Protocol):
    """Score resumes against one job description."""

    def score(self, job_text: str, resume_texts: list[str]) -> np.ndarray:
        """Return one similarity score per resume, in the same order."""
        ...
