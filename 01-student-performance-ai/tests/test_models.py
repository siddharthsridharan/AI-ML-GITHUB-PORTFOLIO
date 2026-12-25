"""Tests for evaluation, training and saving."""

import numpy as np
import pytest

from student_performance.evaluation.cross_validation import make_folds
from student_performance.evaluation.metrics import support_metrics
from student_performance.models.build import GradeRule
from student_performance.models.registry import load_model, save_model
from student_performance.pipeline import run_training


def test_metrics_known_example():
    result = support_metrics(np.array([1, 1, 1, 0, 0]), np.array([1, 1, 0, 1, 0]))
    assert result["precision"] == result["recall"] == pytest.approx(2 / 3)
    assert (result["students_flagged"], result["correctly_flagged"], result["missed"]) == (3, 2, 1)


def test_grade_rule_flags_below_pass_mark_only(frame):
    assert (GradeRule(10).predict(frame) == (frame["G1"] < 10)).all()


def test_every_row_is_held_out_once(frame):
    folds = make_folds(frame, frame["G3"] < 10, 5, 42)
    assert sorted(np.concatenate([held for _, held in folds])) == list(range(len(frame)))
    assert all(not set(train) & set(held) for train, held in folds)


def test_all_four_methods_use_the_same_rows(trained, frame):
    rows = trained[1]["models"]
    assert len(rows) == 4
    for row in rows:
        total = row["students_flagged"] + row["missed"] + row["correctly_not_flagged"]
        assert total == len(frame)


def test_training_is_repeatable(trained, frame, config):
    assert run_training(frame, config)[1] == trained[1]


def test_saved_model_gives_same_predictions(trained, frame, tmp_path):
    model, results = trained
    save_model(model, results, tmp_path)
    loaded, metadata = load_model(tmp_path)
    rows = frame[["G1", "failures"]].astype(float)
    assert metadata["selected_model"] == results["selected_model"]
    assert (loaded.predict_proba(rows) == model.predict_proba(rows)).all()
