"""Check the columns this project uses and define the target."""

from __future__ import annotations

import pandas as pd

# Column name -> (lowest, highest) allowed value. The prediction API uses the same limits.
RANGES = {"G1": (0, 20), "failures": (0, 3), "G3": (0, 20)}


def validate_schema(frame: pd.DataFrame, require_target: bool = True) -> list[str]:
    """Return a list of data problems. An empty list means the data is usable."""
    columns = [c for c in RANGES if c != "G3" or require_target]
    problems = [] if len(frame) else ["The dataset has no rows"]
    for column in columns:
        if column not in frame:
            problems.append(f"Missing column: {column}")
            continue
        values = pd.to_numeric(frame[column], errors="coerce")
        low, high = RANGES[column]
        if count := int(values.isna().sum()):
            problems.append(f"{column}: {count} missing or non-numeric values")
        if count := int(((values < low) | (values > high)).sum()):
            problems.append(f"{column}: {count} values outside {low}-{high}")
        if count := int((values.dropna() % 1 != 0).sum()):
            problems.append(f"{column}: {count} values are not whole numbers")
    return problems


def create_target(final_grade: pd.Series, pass_mark: int) -> pd.Series:
    """Return 1 when the final grade is below the pass mark, otherwise 0."""
    return (final_grade < pass_mark).astype(int).rename("below_pass_mark")
