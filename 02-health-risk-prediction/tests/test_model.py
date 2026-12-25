"""Tests for the network, training and predictions."""

import numpy as np
import pytest

from health_risk.data.load_data import Split
from health_risk.inference.predict import cnn_path, load_cnn, pneumonia_scores
from health_risk.models.baseline import train_logistic_regression
from health_risk.models.cnn import build_cnn, class_weights, describe_layers, train_cnn

SETTINGS = {"learning_rate": 0.001, "max_epochs": 6, "patience": 6, "batch_size": 16}


def test_layer_sizes():
    layers = {row["layer"]: row for row in describe_layers(build_cnn())}
    assert layers["conv_1"]["parameters"] == 16 * (3 * 3 + 1)
    assert layers["pool_2"]["output"] == "7 x 7 x 32"
    assert layers["output"]["parameters"] == 2 * (7 * 7 * 32 + 1)


def test_softmax_scores_add_up_to_one(patterns):
    output = build_cnn().predict(patterns[0], verbose=0)
    np.testing.assert_allclose(output.sum(axis=1), 1, rtol=1e-5)


def test_class_weights_balance_the_classes():
    weights = class_weights(np.array([0, 1, 1, 1]))
    assert weights[0] * 1 == pytest.approx(weights[1] * 3)


def test_training_learns_repeats_and_reloads(patterns, tmp_path):
    split = Split(*patterns)
    model, history = train_cnn(split, split, 1, SETTINGS)
    scores = pneumonia_scores(model, split.images)
    assert ((scores >= 0.5) == split.labels).all()
    assert history["training_loss"][-1] < history["training_loss"][0]

    again, _ = train_cnn(split, split, 1, SETTINGS)
    np.testing.assert_allclose(scores, pneumonia_scores(again, split.images), atol=1e-4)

    model.save(cnn_path(tmp_path, 1))
    np.testing.assert_allclose(scores, pneumonia_scores(load_cnn(tmp_path, 1), split.images))


def test_logistic_regression_learns(patterns):
    split = Split(*patterns)
    model = train_logistic_regression(split)
    assert (model.predict(split.images.reshape(64, -1)) == split.labels).all()


def test_wrong_input_and_missing_model_are_refused(patterns, tmp_path):
    with pytest.raises(ValueError, match="shape"):
        pneumonia_scores(None, patterns[0][..., 0])
    with pytest.raises(ValueError, match="scaled"):
        pneumonia_scores(None, patterns[0] * 255)
    with pytest.raises(FileNotFoundError, match="train.py"):
        load_cnn(tmp_path, 1)
