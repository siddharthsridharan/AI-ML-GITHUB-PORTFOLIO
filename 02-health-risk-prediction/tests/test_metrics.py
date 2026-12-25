"""Tests for the metrics and the saved results."""

import json

import numpy as np
import pytest

from health_risk.config import PROJECT_ROOT, load_config
from health_risk.evaluation.metrics import evaluate


def test_known_example():
    row = evaluate(np.array([0, 0, 1, 1, 1, 1]), np.array([0.1, 0.9, 0.5, 0.8, 0.7, 0.2]))
    assert (row["true_normal"], row["false_alarms"]) == (1, 1)
    assert (row["missed_pneumonia"], row["found_pneumonia"]) == (1, 3)
    assert row["sensitivity"] == 0.75 and row["specificity"] == 0.5
    assert row["balanced_accuracy"] == 0.625
    assert row["precision"] == 0.75 and row["f1"] == 0.75


def test_constant_answer_scores_half():
    row = evaluate(np.array([0, 1, 1, 1]), np.ones(4))
    assert row["balanced_accuracy"] == 0.5 and row["accuracy"] == 0.75


@pytest.mark.parametrize("split", ["val", "test"])
def test_saved_results_are_consistent(split):
    results = json.loads((PROJECT_ROOT / load_config()["paths"]["results"]).read_text("utf-8"))
    normal, pneumonia = results["images"][split]
    models = results[split]
    for row in (models["always_pneumonia"], models["logistic_regression"], *models["cnn"].values()):
        assert row["true_normal"] + row["false_alarms"] == normal
        assert row["missed_pneumonia"] + row["found_pneumonia"] == pneumonia
        expected = (row["found_pneumonia"] / pneumonia + row["true_normal"] / normal) / 2
        assert row["balanced_accuracy"] == pytest.approx(expected, abs=1e-4)
