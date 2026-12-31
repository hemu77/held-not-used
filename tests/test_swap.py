import numpy as np
import pytest

from hnu.swap import (
    orthonormal_rows,
    preference,
    sigmoid,
    smallest_exchange,
    swap_effect,
    swap_projection,
    warning_score,
)

rng = np.random.default_rng(0)


def test_swap_moves_only_the_chosen_part():
    a, b, w = rng.normal(size=16), rng.normal(size=16), rng.normal(size=(2, 16))
    out, rank = swap_projection(a, b, w)
    basis, _ = orthonormal_rows(w)
    assert rank == 2
    np.testing.assert_allclose(basis @ out, basis @ b, atol=1e-12)
    rest = np.eye(16) - basis.T @ basis
    np.testing.assert_allclose(rest @ out, rest @ a, atol=1e-12)


def test_identity_swap_changes_nothing_and_rank_is_reported():
    a, d = rng.normal(size=8), rng.normal(size=8)
    np.testing.assert_allclose(swap_projection(a, a, rng.normal(size=(2, 8)))[0], a)
    assert swap_projection(a, a, np.stack([d, 2 * d]))[1] == 1
    assert swap_projection(a, a, np.zeros((2, 8)))[1] == 0


def test_a_perfect_swap_scores_plus_point_eight_in_both_directions():
    """Plan section 4.4. With a fixed label the two directions would cancel to zero."""
    assert swap_effect((0.1, 0.9), (0.9, 0.1)) == pytest.approx(0.8)
    fixed_label = [preference(0.9, 0.1) - preference(0.1, 0.9)]
    fixed_label.append(-fixed_label[0])
    assert sum(fixed_label) == pytest.approx(0)


def test_probability_hides_sensitivity():
    assert sigmoid(1) - sigmoid(0) == pytest.approx(0.231, abs=5e-4)
    assert sigmoid(6) - sigmoid(5) == pytest.approx(0.004, abs=5e-4)


def test_smallest_exchange_swaps_the_readings_and_is_smallest():
    a, h = rng.normal(size=(2, 12)), rng.normal(size=12)
    delta, rank = smallest_exchange(a, h)
    assert rank == 2
    np.testing.assert_allclose(a @ (h + delta), (a @ h)[::-1])
    null = np.eye(12) - np.linalg.pinv(a) @ a
    other = delta + null @ rng.normal(size=12)
    np.testing.assert_allclose(a @ (h + other), (a @ h)[::-1])
    assert np.linalg.norm(delta) < np.linalg.norm(other)
    assert warning_score(a, h, np.zeros(12)) == 0


def test_warning_score_has_the_right_sign():
    """By hand: s = (1, -1), so delta = (-2, 2) and delta @ (-1, 1) = 4."""
    assert warning_score(np.eye(2), np.array([1.0, -1.0]), np.array([-1.0, 1.0])) == pytest.approx(
        4
    )
