"""Run the full lead workflow.

Status: not implemented (Milestone C).
"""

from __future__ import annotations

from pathlib import Path

from leadgen.schemas import Lead


def run_pipeline(input_path: Path) -> list[Lead]:
    """Process a supplied CSV and return leads for review."""
    raise NotImplementedError("run_pipeline is planned for Milestone C")
