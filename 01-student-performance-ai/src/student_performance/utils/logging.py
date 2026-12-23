"""Configure logging from configs/logging.yaml."""

from __future__ import annotations

import logging
import logging.config

from student_performance.config import load_config


def setup_logging() -> None:
    """Apply the project's logging configuration."""
    logging.config.dictConfig(load_config("logging"))


def get_logger(name: str) -> logging.Logger:
    """Return a named logger."""
    return logging.getLogger(name)
