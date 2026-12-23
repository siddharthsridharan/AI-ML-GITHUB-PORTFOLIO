"""Planned tests (Milestone C). Each is skipped until its feature exists."""

import pytest

pytestmark = pytest.mark.skip(reason="Planned for Milestone C")


def test_patients_do_not_cross_splits():
    raise NotImplementedError


def test_cnn_output_shape():
    raise NotImplementedError
