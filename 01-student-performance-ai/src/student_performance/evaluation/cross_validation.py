"""Compare every model on the same held-out folds."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.inspection import permutation_importance
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold

from student_performance.evaluation.metrics import support_metrics


def make_folds(
    features: pd.DataFrame, target: pd.Series, folds: int, seed: int
) -> list[tuple[np.ndarray, np.ndarray]]:
    """Return stratified (training rows, held-out rows) pairs shared by all models."""
    splitter = StratifiedKFold(n_splits=folds, shuffle=True, random_state=seed)
    return list(splitter.split(features, target))


def compare_models(
    models: dict[str, Any],
    features: pd.DataFrame,
    target: pd.Series,
    folds: list[tuple[np.ndarray, np.ndarray]],
) -> list[dict[str, Any]]:
    """Predict each row with a model that never saw it, then score all rows together."""
    results = []
    for name, model in models.items():
        predicted = np.zeros(len(target), dtype=int)
        fold_f1 = []
        for train, held_out in folds:
            fitted = clone(model).fit(features.iloc[train], target.iloc[train])
            predicted[held_out] = fitted.predict(features.iloc[held_out])
            fold_f1.append(f1_score(target.iloc[held_out], predicted[held_out], zero_division=0))
        results.append(
            {
                "model": name,
                **support_metrics(target.to_numpy(), predicted),
                "fold_f1_min": float(min(fold_f1)),
                "fold_f1_max": float(max(fold_f1)),
            }
        )
    return results


def feature_importance(
    model: Any,
    features: pd.DataFrame,
    target: pd.Series,
    folds: list[tuple[np.ndarray, np.ndarray]],
    seed: int,
) -> dict[str, float]:
    """Return the average F1 lost on held-out rows when a feature is shuffled."""
    drops = []
    for train, held_out in folds:
        fitted = clone(model).fit(features.iloc[train], target.iloc[train])
        result = permutation_importance(
            fitted,
            features.iloc[held_out],
            target.iloc[held_out],
            scoring="f1",
            n_repeats=20,
            random_state=seed,
        )
        drops.append(result.importances_mean)
    return dict(zip(features.columns, np.mean(drops, axis=0).tolist(), strict=True))
