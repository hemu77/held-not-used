"""Reference maths for the swap test, in plain numpy (plan sections 4.4 and 5).

The real hooks work on torch tensors inside a model. Every torch version must agree with
these functions on random inputs. That is what the hook tests check.
"""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
from numpy.typing import NDArray

Array = NDArray[np.float64]


def orthonormal_rows(directions: Array, rcond: float = 1e-10) -> tuple[Array, int]:
    """Orthonormal basis (as rows) of the span of `directions`, and its numerical rank."""
    _, s, vt = np.linalg.svd(np.atleast_2d(directions), full_matrices=False)
    rank = int((s > rcond * s.max()).sum()) if s.size and s.max() > 0 else 0
    return vt[:rank], rank


def swap_projection(receiver: Array, partner: Array, directions: Array) -> tuple[Array, int]:
    """Replace the receiver's part along `directions` with the partner's. The rest is untouched."""
    basis, rank = orthonormal_rows(directions)
    return receiver + (partner - receiver) @ basis.T @ basis, rank


class SwapParts(NamedTuple):
    """The pair swap, cut into two edits. `difference + shared` is the full pair swap."""

    difference: Array  # exchanges which of the two places is legal
    shared: Array  # moves both readings up or down together, so it says nothing about "which"
    rank: int


def split_swap(receiver: Array, partner: Array, readout: Array) -> SwapParts:
    """Decision D-025. Rows of `readout` read place d and place r. Needs rank two.

    A probe can be perfect while the shared part, which is not legality, moves the choice.
    """
    readout = np.atleast_2d(readout)
    _, rank = orthonormal_rows(readout)
    if readout.shape[0] != 2 or rank != 2:
        raise ValueError(f"needs two independent readings, got rank {rank}. Count it separately.")
    change = readout @ (partner - receiver)
    back = np.linalg.pinv(readout)
    mean = np.full(2, change.mean())
    return SwapParts(back @ (change - mean), back @ mean, rank)


def exchange(receiver: Array, partner: Array, line: Array) -> Array:
    """Experiment 2. The edit which gives the receiver the partner's place on this line.

    The line is a difference of means (D-046). Everything beside the line stays as it is.
    """
    length = float(np.linalg.norm(line))
    if length == 0.0:
        raise ValueError("the line has no direction")
    unit = line / length
    edit: Array = ((partner - receiver) @ unit) * unit
    return edit


def preference(p_d: float, p_r: float) -> float:
    """q = P(d) / (P(d) + P(r)). d is legal in the partner walk, r in the receiving walk."""
    return p_d / (p_d + p_r)


def swap_effect(before: tuple[float, float], after: tuple[float, float]) -> float:
    """q after the swap minus q before it. Each tuple is (P(d), P(r))."""
    return preference(*after) - preference(*before)


def sigmoid(x: float) -> float:
    return float(1.0 / (1.0 + np.exp(-x)))


class Exchange(NamedTuple):
    delta: Array
    rank: int
    reachable: bool  # False: no change of the hidden state can exchange these two readings


def smallest_exchange(readout: Array, h: Array, rcond: float = 1e-10) -> Exchange:
    """delta = A+ (reverse(s) - s) with s = A h: the smallest change that swaps two readings."""
    s = readout @ h
    _, rank = orthonormal_rows(readout, rcond)
    if rank == 0:
        return Exchange(np.zeros_like(h), 0, False)
    delta = np.linalg.pinv(readout, rcond=rcond) @ (s[::-1] - s)
    reachable = bool(
        np.allclose(readout @ (h + delta), s[::-1], rtol=1e-6, atol=1e-9 * abs(s).max())
    )
    return Exchange(delta, rank, reachable)


def warning_score(readout: Array, h: Array, grad_illegal_minus_legal: Array) -> float | None:
    """First-order reaction of the illegal-minus-legal logit gap to exchanging the readings.

    None means "no score here". The caller must count it, never replace it by zero.
    """
    exchange = smallest_exchange(readout, h)
    if not exchange.reachable:
        return None
    return float(exchange.delta @ grad_illegal_minus_legal)
