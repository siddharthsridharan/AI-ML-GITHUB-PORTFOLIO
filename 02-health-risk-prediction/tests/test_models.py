"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_models_train_with_fixed_seed():
    raise NotImplementedError


def test_saved_model_round_trip():
    raise NotImplementedError
