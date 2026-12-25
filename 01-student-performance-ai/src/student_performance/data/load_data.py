"""Download and load the UCI Student Performance data (Portuguese course)."""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path

import httpx
import pandas as pd


def extract_csv(archive: bytes, filename: str) -> bytes:
    """Return one CSV from the UCI archive, which holds a second zip file inside."""
    with zipfile.ZipFile(io.BytesIO(archive)) as outer:
        with zipfile.ZipFile(io.BytesIO(outer.read("student.zip"))) as inner:
            return inner.read(filename)


def check_digest(content: bytes, expected: str) -> None:
    """Stop if the file differs from the version this project was built with."""
    actual = hashlib.sha256(content).hexdigest()
    if actual != expected:
        raise ValueError(f"Unexpected file contents: expected {expected}, got {actual}")


def download(url: str, filename: str, sha256: str, output: Path) -> Path:
    """Download the dataset, check it and save it."""
    response = httpx.get(url, timeout=60, follow_redirects=True)
    response.raise_for_status()
    content = extract_csv(response.content, filename)
    check_digest(content, sha256)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(content)
    return output


def load_raw(path: Path, sha256: str | None = None) -> pd.DataFrame:
    """Read the raw file, checking its contents when a digest is given."""
    if not path.is_file():
        raise FileNotFoundError(f"{path} is missing. Run: python scripts/download_data.py")
    content = path.read_bytes()
    if sha256:
        check_digest(content, sha256)
    return pd.read_csv(io.BytesIO(content), sep=";")
