"""Store research runs and human decisions in SQLite."""

from __future__ import annotations

import sqlite3
import uuid
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from leadgen.errors import NotFoundError, ReviewError
from leadgen.schemas import Brief, Lead, Status

TABLES = """
CREATE TABLE IF NOT EXISTS runs (
    id TEXT PRIMARY KEY, brief TEXT NOT NULL, planner TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS leads (
    id TEXT PRIMARY KEY, run_id TEXT NOT NULL REFERENCES runs(id), data TEXT NOT NULL,
    status TEXT NOT NULL, reviewer TEXT, note TEXT, decided_at TEXT
);
"""


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


class LeadStore:
    """Save leads and allow only valid review decisions."""

    def __init__(self, path: Path) -> None:
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.executescript(TABLES)

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def save_run(self, brief: Brief, planner: str, leads: list[Lead]) -> str:
        """Save a finished run and return its ID."""
        run_id = uuid.uuid4().hex[:8]
        with self._connect() as connection:
            connection.execute(
                "INSERT INTO runs VALUES (?, ?, ?, ?)",
                (run_id, brief.model_dump_json(), planner, _now()),
            )
            connection.executemany(
                "INSERT INTO leads (id, run_id, data, status) VALUES (?, ?, ?, ?)",
                [
                    (f"{run_id}-{lead.company.id}", run_id, lead.model_dump_json(), lead.status)
                    for lead in leads
                ],
            )
        return run_id

    def get_run(self, run_id: str) -> dict[str, Any]:
        """Return a run's brief and the number of leads in each state."""
        with self._connect() as connection:
            run = connection.execute("SELECT * FROM runs WHERE id = ?", (run_id,)).fetchone()
            if run is None:
                raise NotFoundError("Research run not found")
            counts = connection.execute(
                "SELECT status, COUNT(*) FROM leads WHERE run_id = ? GROUP BY status", (run_id,)
            ).fetchall()
        return {
            "id": run["id"],
            "brief": Brief.model_validate_json(run["brief"]).model_dump(),
            "planner": run["planner"],
            "created_at": run["created_at"],
            "counts": {status: count for status, count in counts},
        }

    def list_leads(self, run_id: str, status: Status | None = None) -> list[dict[str, Any]]:
        """Return the leads in a run, optionally in one state."""
        self.get_run(run_id)
        query, values = "SELECT * FROM leads WHERE run_id = ?", [run_id]
        if status:
            query, values = f"{query} AND status = ?", [run_id, status.value]
        with self._connect() as connection:
            rows = connection.execute(f"{query} ORDER BY id", values).fetchall()
        return [self._to_dict(row) for row in rows]

    def get_lead(self, lead_id: str) -> dict[str, Any]:
        """Return one lead with its evidence."""
        with self._connect() as connection:
            row = connection.execute("SELECT * FROM leads WHERE id = ?", (lead_id,)).fetchone()
        if row is None:
            raise NotFoundError("Lead not found")
        return self._to_dict(row)

    def decide(self, lead_id: str, approve: bool, reviewer: str, note: str) -> dict[str, Any]:
        """Record a person's decision. Only leads with complete evidence can be approved."""
        allowed = [Status.AWAITING_REVIEW]
        if not approve:
            allowed += [Status.CONFLICT, Status.INSUFFICIENT_EVIDENCE, Status.DUPLICATE]
        new_status = Status.APPROVED if approve else Status.REJECTED
        marks = ", ".join("?" * len(allowed))
        with self._connect() as connection:
            # The state is checked in the same statement, so two reviewers cannot both decide.
            changed = connection.execute(
                "UPDATE leads SET status = ?, reviewer = ?, note = ?, decided_at = ? "
                f"WHERE id = ? AND status IN ({marks})",
                (new_status.value, reviewer, note, _now(), lead_id, *[s.value for s in allowed]),
            ).rowcount
        lead = self.get_lead(lead_id)
        if not changed:
            action = "approved" if approve else "rejected"
            raise ReviewError(f"A lead with status '{lead['status']}' cannot be {action}")
        return lead

    @staticmethod
    def _to_dict(row: sqlite3.Row) -> dict[str, Any]:
        lead = Lead.model_validate_json(row["data"]).model_dump(mode="json")
        decision = {key: row[key] for key in ("reviewer", "note", "decided_at")}
        return {**lead, "id": row["id"], "status": row["status"], **decision}
