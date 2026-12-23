"""Check uploads before parsing.

Status: not implemented (Milestone B).
"""

from __future__ import annotations

from pathlib import Path


def validate_file(path: Path, max_size_mb: int) -> list[str]:
    """Report unsupported types, size problems and mismatched content."""
    raise NotImplementedError("validate_file is planned for Milestone B")
