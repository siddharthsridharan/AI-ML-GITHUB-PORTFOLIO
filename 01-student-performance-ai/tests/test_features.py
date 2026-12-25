"""Tests that later information cannot reach the model."""

import pytest

from student_performance.features.preprocess import select_features


@pytest.mark.parametrize("column", ["G2", "G3", "absences"])
def test_later_information_is_refused(frame, column):
    with pytest.raises(ValueError, match="Not known at prediction time"):
        select_features(frame, ["G1", column])


def test_changing_final_grade_does_not_change_inputs(frame):
    names = ["G1", "failures"]
    changed = frame.assign(G3=0)
    assert select_features(frame, names).equals(select_features(changed, names))
