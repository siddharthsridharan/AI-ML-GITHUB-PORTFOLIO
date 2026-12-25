"""Remember saved jobs in SQLite. Only job IDs are stored, never the student's profile."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path


class SavedJobs:
    """Saved jobs for one person on one computer."""

    def __init__(self, path: Path) -> None:
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.execute("CREATE TABLE IF NOT EXISTS saved (job_id TEXT PRIMARY KEY)")

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.path)
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def all(self) -> list[str]:
        """Return the saved job IDs."""
        with self._connect() as connection:
            rows = connection.execute("SELECT job_id FROM saved ORDER BY job_id").fetchall()
        return [row[0] for row in rows]

    def add(self, job_id: str) -> None:
        """Save a job. Saving it twice has no extra effect."""
        with self._connect() as connection:
            connection.execute("INSERT OR IGNORE INTO saved VALUES (?)", (job_id,))

    def remove(self, job_id: str) -> None:
        """Remove a job if it was saved."""
        with self._connect() as connection:
            connection.execute("DELETE FROM saved WHERE job_id = ?", (job_id,))
