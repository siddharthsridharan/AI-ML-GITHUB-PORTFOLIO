"""Tests that each dashboard page works, with and without a trained model."""

import sys

import numpy as np
import pytest
from streamlit.testing.v1 import AppTest

from health_risk.config import PROJECT_ROOT

FRONTEND = PROJECT_ROOT / "frontend"


@pytest.fixture
def common(monkeypatch):
    monkeypatch.syspath_prepend(str(FRONTEND))
    import common

    yield common
    for name in ("common", "charts"):
        sys.modules.pop(name, None)


def run(page):
    app = AppTest.from_file(str(FRONTEND / page), default_timeout=30).run()
    assert not app.exception
    return app


@pytest.mark.parametrize("page", ["streamlit_app.py", "pages/1_how_it_works.py"])
def test_result_pages_open(common, page):
    assert run(page).title


def test_image_pages_show_mistakes(common, monkeypatch):
    data = np.zeros((3, 28, 28)), np.array([0, 0, 1]), np.array([0.95, 0.1, 0.2])
    monkeypatch.setattr(common, "test_images", lambda: data)
    app = run("pages/2_sample_images.py")
    assert [item.value for item in app.metric] == ["Pneumonia", "Normal", "0.950"]
    app = run("pages/3_mistakes.py")
    assert app.radio[0].options == ["False alarms (1)", "Missed pneumonia (1)"]


def test_missing_model_is_explained(common, monkeypatch):
    def missing():
        raise FileNotFoundError("No trained model found. Run: python scripts/train.py")

    monkeypatch.setattr(common, "_score_test_images", missing)
    assert "scripts/train.py" in run("pages/2_sample_images.py").error[0].value
