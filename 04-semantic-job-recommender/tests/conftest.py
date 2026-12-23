"""Shared fixtures."""

import pytest

from job_recommender.config import load_config


@pytest.fixture(scope="session")
def config():
    """Main project configuration."""
    return load_config()
