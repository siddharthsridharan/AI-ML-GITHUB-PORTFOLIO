"""Shared fixtures. Test images are random or simple patterns, never X-rays."""

import numpy as np
import pytest


@pytest.fixture
def raw():
    """A tiny file in the PneumoniaMNIST format, with two exact copies."""
    rng = np.random.default_rng(0)
    data = {}
    for name in ("train", "val", "test"):
        data[f"{name}_images"] = rng.integers(0, 256, (6, 28, 28), dtype=np.uint8)
        data[f"{name}_labels"] = np.array([[0], [1]] * 3, dtype=np.uint8)
    data["train_images"][5] = data["train_images"][1]
    data["val_images"][0] = data["train_images"][0]
    return data


@pytest.fixture
def patterns():
    """Easy images: one class is bright on the left, the other on the right."""
    labels = np.arange(64) % 2
    images = np.zeros((64, 28, 28, 1), dtype="float32")
    images[labels == 0, :, :14] = 1
    images[labels == 1, :, 14:] = 1
    return images, labels
