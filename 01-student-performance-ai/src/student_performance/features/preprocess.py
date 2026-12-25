"""Select the inputs that are known when the prediction is made."""

from __future__ import annotations

import pandas as pd

# G3 is the target. G2 and the full-year absence count arrive after the prediction.
NOT_AVAILABLE_YET = frozenset({"G2", "G3", "absences"})


def select_features(frame: pd.DataFrame, features: list[str]) -> pd.DataFrame:
    """Return the model inputs, refusing any column that would leak later information."""
    if leaked := NOT_AVAILABLE_YET.intersection(features):
        raise ValueError(f"Not known at prediction time: {sorted(leaked)}")
    return frame[features].astype(float)
