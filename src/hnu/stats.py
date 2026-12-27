"""Small, exact statistics used by the registered rules (plan section 8)."""

from __future__ import annotations

from math import ceil, log

import numpy as np
from scipy.stats import beta

ALPHA_FAMILY = 0.05
ALPHA_CLAIM = ALPHA_FAMILY / 3


def binomial_upper(failures: int, n: int, alpha: float) -> float:
    """One-sided exact (Clopper-Pearson) upper bound on a rate."""
    return 1.0 if failures >= n else float(beta.ppf(1 - alpha, failures + 1, n - failures))


def tasks_needed_with_zero_failures(max_rate: float, alpha: float) -> int:
    """Smallest n for which zero failures certify a rate of at most max_rate."""
    return ceil(log(alpha) / log(1 - max_rate))


def holm_cutoffs(m: int, alpha: float) -> list[float]:
    return [alpha / (m - i) for i in range(m)]


def holm_reject(p_values: list[float], alpha: float) -> list[bool]:
    """Holm step-down decisions, in the original order. Missing assays must be passed as p = 1."""
    order = np.argsort(p_values, kind="stable")
    out = [False] * len(p_values)
    for cutoff, i in zip(holm_cutoffs(len(p_values), alpha), order, strict=True):
        if p_values[i] > cutoff:
            break
        out[i] = True
    return out
