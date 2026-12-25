"""Tests for a single prediction."""

import pytest

from student_performance.inference.predict import predict_one


@pytest.mark.parametrize(("grade", "expected"), [(9, True), (10, False)])
def test_result_includes_score_and_rule(trained, grade, expected):
    model, metadata = trained
    result = predict_one(model, metadata, grade, 0)
    assert 0 <= result["model_score"] <= 1
    assert result["grade_rule_suggests_check_in"] is expected


def test_very_low_grade_is_flagged(trained):
    assert predict_one(*trained, 4, 2)["suggest_check_in"]
