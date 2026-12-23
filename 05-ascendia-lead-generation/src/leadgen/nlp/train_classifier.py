"""Train the industry classifier.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from typing import Any

import pandas as pd


def train_classifier(texts: pd.Series, labels: pd.Series, params: dict[str, Any]) -> Any:
    """Fit TF-IDF and Logistic Regression on labelled data."""
    raise NotImplementedError("train_classifier is planned for Milestone C")
