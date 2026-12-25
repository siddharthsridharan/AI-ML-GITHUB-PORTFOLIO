"""Evaluate the models, then fit the chosen one on all rows."""

from __future__ import annotations

from typing import Any

import pandas as pd
import sklearn

from student_performance.data.schema import create_target, validate_schema
from student_performance.evaluation.cross_validation import (
    compare_models,
    feature_importance,
    make_folds,
)
from student_performance.features.preprocess import select_features
from student_performance.models.build import build_models


def summarize_data(frame: pd.DataFrame, target: pd.Series) -> dict[str, Any]:
    """Return aggregate figures for the dashboard. No individual rows are included."""
    bands = pd.cut(
        frame["G1"], [-1, 7, 9, 11, 13, 20], labels=["0-7", "8-9", "10-11", "12-13", "14+"]
    )
    grouped = target.groupby(bands, observed=True)
    return {
        "students": len(frame),
        "below_pass_mark": int(target.sum()),
        "final_grade_counts": {
            str(grade): int((frame["G3"] == grade).sum()) for grade in range(21)
        },
        "by_first_grade": [
            {"first_grade": str(band), "students": len(rows), "below_pass_mark": int(rows.sum())}
            for band, rows in grouped
        ],
    }


def run_training(frame: pd.DataFrame, config: dict[str, Any]) -> tuple[Any, dict[str, Any]]:
    """Return the fitted model with the best cross-validated F1, and all measured results."""
    if problems := validate_schema(frame):
        raise ValueError("; ".join(problems))
    settings, seed = config["prediction"], config["random_seed"]
    features = select_features(frame, settings["features"])
    target = create_target(frame[settings["target"]], settings["pass_mark"])
    models = build_models(config["models"], settings["pass_mark"], seed)
    folds = make_folds(features, target, config["evaluation"]["folds"], seed)

    comparison = compare_models(models, features, target, folds)
    learned = [row for row in comparison if row["model"] != "grade_rule"]
    selected = max(learned, key=lambda row: row["f1"])["model"]
    results = {
        "method": f"{len(folds)}-fold stratified cross-validation, seed {seed}",
        "scikit_learn_version": sklearn.__version__,
        "features": settings["features"],
        "pass_mark": settings["pass_mark"],
        "selected_model": selected,
        "dataset": summarize_data(frame, target),
        "models": comparison,
        "feature_importance": feature_importance(models[selected], features, target, folds, seed),
    }
    return models[selected].fit(features, target), results
