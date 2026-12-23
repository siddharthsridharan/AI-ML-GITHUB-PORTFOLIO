"""Export approved leads.

Status: not implemented (Milestone D).
"""

from __future__ import annotations

from pathlib import Path

from leadgen.schemas import Lead


def export_leads(leads: list[Lead], output: Path) -> Path:
    """Write approved leads and escape spreadsheet formulas."""
    raise NotImplementedError("export_leads is planned for Milestone D")
