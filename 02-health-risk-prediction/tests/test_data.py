"""Tests for loading and cleaning the images."""

import numpy as np
import pytest

from health_risk.data.load_data import check_digest, load_splits, prepare


def test_copies_are_removed_from_training_and_validation(raw):
    splits = prepare(raw)
    assert [len(splits[name].images) for name in ("train", "val", "test")] == [5, 5, 6]
    training = {image.tobytes() for image in splits["train"].images}
    assert not any(image.tobytes() in training for image in splits["val"].images)


def test_images_are_scaled(raw):
    images, labels = prepare(raw)["test"]
    assert images.shape == (6, 28, 28, 1) and labels.shape == (6,)
    assert images.dtype == np.float32 and 0 <= images.min() and images.max() <= 1


def test_test_set_stays_complete(raw):
    raw["test_images"][1] = raw["test_images"][0]
    assert len(prepare(raw)["test"].images) == 6


@pytest.mark.parametrize(
    ("key", "value", "message"),
    [
        ("train_labels", np.full((6, 1), 2), "labels must be"),
        ("val_labels", np.zeros((5, 1)), "labels must be"),
        ("test_images", np.zeros((6, 32, 32), np.uint8), "28 x 28"),
    ],
)
def test_wrong_data_is_refused(raw, key, value, message):
    raw[key] = value
    with pytest.raises(ValueError, match=message):
        prepare(raw)


def test_changed_or_missing_file_is_refused(tmp_path):
    with pytest.raises(ValueError, match="Unexpected file"):
        check_digest(b"changed", "0" * 64)
    with pytest.raises(FileNotFoundError, match="download_data"):
        load_splits(tmp_path / "missing.npz", "")
