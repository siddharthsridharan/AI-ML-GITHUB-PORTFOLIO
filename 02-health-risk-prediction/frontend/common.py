"""Data loading and text shared by the dashboard pages."""

from __future__ import annotations

import json
from typing import Any

import numpy as np
import streamlit as st

from health_risk.config import PROJECT_ROOT, load_config
from health_risk.data.load_data import LABELS, load_splits
from health_risk.evaluation.metrics import THRESHOLD
from health_risk.inference.predict import load_cnn, pneumonia_scores

NOTICE = "For education only. This is not a medical tool, and it cannot diagnose anyone."
CREDIT = "Images: PneumoniaMNIST (MedMNIST v2), CC BY 4.0. Enlarged from 28 x 28 pixels."


def read_report(name: str) -> dict[str, Any]:
    """Read measured results saved by the scripts."""
    path = PROJECT_ROOT / load_config()["paths"][name]
    return json.loads(path.read_text(encoding="utf-8"))


@st.cache_data(show_spinner="Scoring the test images...")
def _score_test_images() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    config = load_config()
    paths = config["paths"]
    test = load_splits(PROJECT_ROOT / paths["data"], config["dataset"]["sha256"])["test"]
    model = load_cnn(PROJECT_ROOT / paths["artifacts"], config["training"]["seeds"][0])
    return test.images[..., 0], test.labels, pneumonia_scores(model, test.images)


def test_images() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return test images, labels and CNN scores, or explain what is missing."""
    try:
        return _score_test_images()
    except FileNotFoundError as exc:
        st.error(str(exc))
        st.stop()


def enlarge(image: np.ndarray, factor: int = 8) -> np.ndarray:
    """Repeat pixels, so the picture shows only what the model sees."""
    return image.repeat(factor, axis=0).repeat(factor, axis=1)


def predicted_label(score: float) -> str:
    """Turn a score into a class name."""
    return LABELS[int(score >= THRESHOLD)]
