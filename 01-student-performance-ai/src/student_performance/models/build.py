"""Define the four methods that are compared."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


class GradeRule(ClassifierMixin, BaseEstimator):
    """Baseline: flag a student whose first-period grade is below the pass mark."""

    def __init__(self, pass_mark: int = 10) -> None:
        self.pass_mark = pass_mark

    def fit(self, features: pd.DataFrame, target: pd.Series) -> GradeRule:
        """Nothing is learned; this only records the class labels."""
        self.classes_ = np.array([0, 1])
        return self

    def predict(self, features: pd.DataFrame) -> np.ndarray:
        """Return 1 for every first-period grade below the pass mark."""
        return (features["G1"] < self.pass_mark).to_numpy().astype(int)


def build_models(params: dict[str, dict[str, Any]], pass_mark: int, seed: int) -> dict[str, Any]:
    """Return unfitted models. Scaling sits inside each pipeline, so it never sees test rows."""
    return {
        "grade_rule": GradeRule(pass_mark),
        "logistic_regression": make_pipeline(
            StandardScaler(), LogisticRegression(**params["logistic_regression"])
        ),
        "random_forest": RandomForestClassifier(random_state=seed, **params["random_forest"]),
        "neural_network": make_pipeline(
            StandardScaler(), MLPClassifier(random_state=seed, **params["neural_network"])
        ),
    }
