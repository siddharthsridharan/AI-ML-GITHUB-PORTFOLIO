"""Shared fixtures."""

import pytest

from health_risk.config import load_config


@pytest.fixture(scope="session")
def config():
    """Main project configuration."""
    return load_config()
