"""Make random operations repeatable."""

from __future__ import annotations

import random

import numpy as np


def set_seed(seed: int) -> None:
    """Seed Python and NumPy. Pass the same seed to scikit-learn as random_state."""
    random.seed(seed)
    np.random.seed(seed)
