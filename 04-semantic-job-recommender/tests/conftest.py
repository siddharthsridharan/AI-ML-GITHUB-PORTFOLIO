"""Shared fixtures. All jobs in the tests are fictional."""

import pytest

from api.main import create_app
from job_recommender.data import load_jobs, load_skills
from job_recommender.matching.recommender import Recommender


@pytest.fixture(scope="session")
def skills():
    return load_skills()


@pytest.fixture(scope="session")
def recommender(skills):
    return Recommender(load_jobs(), skills)


@pytest.fixture
def client(tmp_path):
    return create_app(tmp_path / "saved.db").test_client()
