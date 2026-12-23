"""Planned tests (Milestone B). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone B")


def test_preprocessor_fits_training_data_only():
    raise NotImplementedError


def test_class_weights_match_label_counts():
    raise NotImplementedError
