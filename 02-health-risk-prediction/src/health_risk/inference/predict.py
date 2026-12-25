"""Load saved models and score images."""

from __future__ import annotations

from pathlib import Path

import keras
import numpy as np


def cnn_path(directory: Path, seed: int) -> Path:
    """Return where the CNN trained with this seed is saved."""
    return directory / f"cnn_seed_{seed}.keras"


def load_cnn(directory: Path, seed: int) -> keras.Model:
    """Load a CNN trained on this computer."""
    path = cnn_path(directory, seed)
    if not path.is_file():
        raise FileNotFoundError("No trained model found. Run: python scripts/train.py")
    return keras.saving.load_model(path)


def pneumonia_scores(model: keras.Model, images: np.ndarray) -> np.ndarray:
    """Return a score from 0 to 1 for each image. It is not a medical probability."""
    if images.ndim != 4 or images.shape[1:] != (28, 28, 1):
        raise ValueError("Images must have the shape (n, 28, 28, 1)")
    if images.min() < 0 or images.max() > 1:
        raise ValueError("Pixels must be scaled to 0-1")
    return model.predict(images, batch_size=256, verbose=0)[:, 1]
