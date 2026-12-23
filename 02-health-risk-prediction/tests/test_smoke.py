"""Smoke tests: every module imports and every config file parses."""

import importlib
import pkgutil

import pytest
import yaml

import health_risk
from health_risk.config import CONFIG_DIR, load_config
from health_risk.utils.logging import setup_logging
from health_risk.utils.seed import set_seed

MODULES = [m.name for m in pkgutil.walk_packages(health_risk.__path__, "health_risk.")]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


@pytest.mark.parametrize("path", sorted(CONFIG_DIR.rglob("*.yaml")), ids=lambda p: p.stem)
def test_config_parses(path):
    assert isinstance(yaml.safe_load(path.read_text(encoding="utf-8")), dict)


def test_missing_config_is_reported():
    with pytest.raises(FileNotFoundError):
        load_config("does_not_exist")


def test_seed_makes_numpy_repeatable():
    import numpy as np

    set_seed(42)
    first = np.random.rand(3)
    set_seed(42)
    assert (first == np.random.rand(3)).all()


def test_logging_config_is_valid():
    setup_logging()
