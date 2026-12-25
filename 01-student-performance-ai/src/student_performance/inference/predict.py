"""Make one prediction with the saved model."""

from __future__ import annotations

from typing import Any

import pandas as pd


def predict_one(
    model: Any, metadata: dict[str, Any], first_grade: int, failures: int
) -> dict[str, Any]:
    """Return the model's result beside the simple grade rule."""
    row = pd.DataFrame([{"G1": float(first_grade), "failures": float(failures)}])
    row = row[metadata["features"]]
    return {
        "model": metadata["selected_model"],
        "suggest_check_in": bool(model.predict(row)[0]),
        "model_score": round(float(model.predict_proba(row)[0, 1]), 3),
        "grade_rule_suggests_check_in": first_grade < metadata["pass_mark"],
        "note": "A prompt for a conversation with a tutor, not a judgement of ability.",
    }
