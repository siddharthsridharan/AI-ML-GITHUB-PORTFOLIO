"""Shared fixtures.

``frame`` holds made-up values for testing the code. It is never used for reported results.
"""

import json

import numpy as np
import pandas as pd
import pytest

from api.main import create_app
from student_performance.config import load_config
from student_performance.models.registry import save_model
from student_performance.pipeline import run_training


@pytest.fixture(scope="session")
def config():
    """Project configuration with a smaller forest, to keep tests quick."""
    settings = load_config()
    settings["models"]["random_forest"]["n_estimators"] = 20
    return settings


@pytest.fixture(scope="session")
def frame():
    """Made-up records in which the final grade roughly follows the first one."""
    rng = np.random.default_rng(0)
    first = rng.integers(4, 19, 120)
    final = np.clip(first + rng.integers(-3, 4, 120), 0, 20)
    return pd.DataFrame({"G1": first, "failures": rng.integers(0, 3, 120), "G3": final})


@pytest.fixture(scope="session")
def trained(frame, config):
    """A model and results made from the test records."""
    return run_training(frame, config)


@pytest.fixture(scope="session")
def client(trained, tmp_path_factory):
    """API client backed by the test model."""
    model, results = trained
    folder = tmp_path_factory.mktemp("trained")
    save_model(model, results, folder)
    (folder / "results.json").write_text(json.dumps(results), encoding="utf-8")
    return create_app(folder, folder / "results.json").test_client()
