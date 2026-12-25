"""Tests for data checks and the target."""

import pandas as pd
import pytest

from student_performance.data.load_data import check_digest, load_raw
from student_performance.data.schema import create_target, validate_schema


def test_good_data_has_no_problems(frame):
    assert validate_schema(frame) == []


def test_missing_column_is_reported(frame):
    assert validate_schema(frame.drop(columns="G1")) == ["Missing column: G1"]


@pytest.mark.parametrize("value", [-1, 21, 9.5, None, "abc"])
def test_bad_grade_is_reported(value):
    assert validate_schema(pd.DataFrame({"G1": [value], "failures": [0], "G3": [10]}))


def test_empty_data_is_reported(frame):
    assert "The dataset has no rows" in validate_schema(frame.head(0))


def test_target_is_strictly_below_pass_mark():
    assert create_target(pd.Series([9, 10, 11]), 10).tolist() == [1, 0, 0]


def test_changed_file_is_rejected():
    with pytest.raises(ValueError, match="Unexpected file contents"):
        check_digest(b"changed", "0" * 64)


def test_missing_file_explains_next_step(tmp_path):
    with pytest.raises(FileNotFoundError, match="download_data"):
        load_raw(tmp_path / "missing.csv")
