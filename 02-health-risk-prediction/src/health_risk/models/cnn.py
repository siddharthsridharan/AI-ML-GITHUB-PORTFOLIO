"""The convolutional neural network (CNN)."""

from __future__ import annotations

from typing import Any

import keras
import numpy as np
import tensorflow as tf

from health_risk.data.load_data import Split


def build_cnn(learning_rate: float = 0.001) -> keras.Model:
    """Build two rounds of convolution and pooling, then a softmax layer."""
    layers = keras.layers
    model = keras.Sequential(
        [
            layers.Input((28, 28, 1), name="image"),
            layers.Conv2D(16, 3, padding="same", activation="relu", name="conv_1"),
            layers.MaxPooling2D(2, name="pool_1"),
            layers.Conv2D(32, 3, padding="same", activation="relu", name="conv_2"),
            layers.MaxPooling2D(2, name="pool_2"),
            layers.Flatten(name="flatten"),
            layers.Dropout(0.3, name="dropout"),
            layers.Dense(2, activation="softmax", name="output"),
        ],
        name="small_cnn",
    )
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate),
        loss="sparse_categorical_crossentropy",
    )
    return model


def class_weights(labels: np.ndarray) -> dict[int, float]:
    """Give both classes the same total weight, because pneumonia images are more common."""
    counts = np.bincount(labels, minlength=2)
    return {label: len(labels) / (2 * count) for label, count in enumerate(counts)}


def train_cnn(
    train: Split, val: Split, seed: int, settings: dict[str, Any]
) -> tuple[keras.Model, dict[str, list[float]]]:
    """Train until validation loss stops improving, then keep the best version."""
    keras.utils.set_random_seed(seed)
    tf.config.experimental.enable_op_determinism()  # The same seed gives the same model.
    model = build_cnn(settings["learning_rate"])
    stop = keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=settings["patience"], restore_best_weights=True
    )
    history = model.fit(
        train.images,
        train.labels,
        validation_data=(val.images, val.labels),
        epochs=settings["max_epochs"],
        batch_size=settings["batch_size"],
        class_weight=class_weights(train.labels),
        callbacks=[stop],
        verbose=0,
    )
    return model, {
        "training_loss": [round(value, 4) for value in history.history["loss"]],
        "validation_loss": [round(value, 4) for value in history.history["val_loss"]],
    }


def describe_layers(model: keras.Model) -> list[dict[str, Any]]:
    """List each layer with its output shape and number of learned values."""
    return [
        {
            "layer": layer.name,
            "type": type(layer).__name__,
            "output": " x ".join(str(size) for size in layer.output.shape[1:]),
            "parameters": layer.count_params(),
        }
        for layer in model.layers
    ]
