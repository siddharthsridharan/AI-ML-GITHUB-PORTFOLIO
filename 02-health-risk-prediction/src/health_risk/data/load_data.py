"""Download PneumoniaMNIST and prepare its images."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import NamedTuple

import httpx
import numpy as np

LABELS = ("Normal", "Pneumonia")
SPLITS = ("train", "val", "test")


class Split(NamedTuple):
    """Images scaled to 0-1 with shape (n, 28, 28, 1), and labels (1 = pneumonia)."""

    images: np.ndarray
    labels: np.ndarray


def check_digest(content: bytes, expected: str) -> None:
    """Stop if the file differs from the version this project was built with."""
    actual = hashlib.sha256(content).hexdigest()
    if actual != expected:
        raise ValueError(f"Unexpected file contents: expected {expected}, got {actual}")


def download(url: str, sha256: str, output: Path) -> None:
    """Download the dataset, check it and save it."""
    response = httpx.get(url, timeout=120, follow_redirects=True)
    response.raise_for_status()
    check_digest(response.content, sha256)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(response.content)


def new_images(images: np.ndarray, seen: set[bytes]) -> np.ndarray:
    """Mark images that were not seen before, and remember them."""
    keep = np.zeros(len(images), dtype=bool)
    for index, image in enumerate(images):
        key = image.tobytes()
        keep[index] = key not in seen
        seen.add(key)
    return keep


def prepare(raw: dict[str, np.ndarray]) -> dict[str, Split]:
    """Scale pixels and remove exact copies from training and validation.

    A validation image that is also in training would make the score look too good.
    The test set stays complete, so results can be compared with other work.
    """
    seen: set[bytes] = set()
    splits = {}
    for name in SPLITS:
        images, labels = raw[f"{name}_images"], raw[f"{name}_labels"].ravel()
        if images.shape[1:] != (28, 28) or images.dtype != np.uint8:
            raise ValueError(f"{name}: expected 28 x 28 images with 8-bit pixels")
        if len(images) != len(labels) or not np.isin(labels, (0, 1)).all():
            raise ValueError(f"{name}: labels must be 0 or 1, one for each image")
        keep = new_images(images, seen)
        if name == "test":
            keep[:] = True
        scaled = images[keep, :, :, None].astype("float32") / 255
        splits[name] = Split(scaled, labels[keep].astype("int64"))
    return splits


def load_splits(path: Path, sha256: str) -> dict[str, Split]:
    """Check and load the downloaded file."""
    if not path.is_file():
        raise FileNotFoundError("The dataset is missing. Run: python scripts/download_data.py")
    check_digest(path.read_bytes(), sha256)
    with np.load(path, allow_pickle=False) as raw:
        return prepare(dict(raw))
