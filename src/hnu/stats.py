"""Small, exact statistics used by the registered rules (plan section 8)."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from scipy.stats import beta

ALPHA = 0.05  # one main claim (D-030)


def binomial_upper(failures: int, n: int, alpha: float) -> float:
    """One-sided exact (Clopper-Pearson) upper bound on a rate."""
    if not 0 <= failures <= n or n < 1:
        raise ValueError(f"{failures} failures in {n} tasks is not possible")
    return 1.0 if failures == n else float(beta.ppf(1 - alpha, failures + 1, n - failures))


def tasks_needed(max_rate: float, alpha: float, allowed: int = 0) -> int:
    """Smallest n for which at most `allowed` failures still certify a rate of at most max_rate."""
    n = allowed + 1
    while binomial_upper(allowed, n, alpha) > max_rate:
        n += 1
    return n


def ranking_accuracy(legal: Sequence[float], illegal: Sequence[float]) -> float:
    """Decision D-024: how often the probe puts the legal place above the blocked one. Ties: half.

    Both places are neighbours. So a probe which knows only the map gets exactly 0.5 here.
    """
    a, b = np.asarray(legal, dtype=float), np.asarray(illegal, dtype=float)
    if a.shape != b.shape or a.size == 0 or not (np.isfinite(a) & np.isfinite(b)).all():
        raise ValueError("needs two equal lists of finite scores")
    return float(np.mean((a > b) + 0.5 * (a == b)))


def follows_the_change(when_legal: Sequence[float], when_blocked: Sequence[float]) -> float:
    """Decision D-040: does a score follow the rule? For the probe and for the model's own scores.

    One entry per matched pair: score of x minus score of y, once in the walk where x is legal and
    once in the walk where x is blocked. How often is it higher when x is legal? Ties: half.
    A fixed love for one letter is in both numbers, so it cancels. 0.5 is guessing, 1 is perfect.
    """
    return ranking_accuracy(when_legal, when_blocked)


def holm_cutoffs(m: int, alpha: float) -> list[float]:
    return [alpha / (m - i) for i in range(m)]


def holm_reject(p_values: Sequence[float | None], alpha: float) -> list[bool]:
    """Holm step-down decisions, in the original order. None is a missing assay and counts as 1."""
    p = [1.0 if v is None else float(v) for v in p_values]
    if not all(0 <= v <= 1 for v in p):  # also catches NaN
        raise ValueError(f"p-values must be between 0 and 1: {p}")
    order = np.argsort(p, kind="stable")
    out = [False] * len(p)
    for cutoff, i in zip(holm_cutoffs(len(p), alpha), order, strict=True):
        if p[i] > cutoff:
            break
        out[i] = True
    return out
