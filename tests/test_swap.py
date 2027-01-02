import numpy as np
import pytest

from hnu.swap import (
    exchange,
    orthonormal_rows,
    preference,
    sigmoid,
    smallest_exchange,
    split_swap,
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
    delta, rank, reachable = smallest_exchange(a, h)
    assert (rank, reachable) == (2, True)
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


def test_an_exchange_which_cannot_be_done_gives_no_score():
    lines, h = np.array([[1.0, 0.0], [2.0, 0.0]]), np.array([1.0, 0.0])
    assert smallest_exchange(lines, h).reachable is False
    assert warning_score(lines, h, np.ones(2)) is None
    assert warning_score(np.zeros((2, 2)), h, np.ones(2)) is None
    assert smallest_exchange(1e-12 * np.eye(2), np.array([1.0, 0.0])).rank == 2


def test_the_shared_part_can_move_the_choice_without_any_legality():
    """The trap behind D-025. The probe is perfect, but only the shared part reaches the choice."""
    readout, use = np.array([[1.0, 1.0, 0.0], [-1.0, 1.0, 0.0]]), np.array([0.0, 1.8, 0.1])
    here = np.array([1.0, 0.5, 1.0])
    parts = split_swap(here, -here, readout)
    assert (readout @ here)[0] > (readout @ here)[1]
    assert use @ parts.difference == pytest.approx(0)
    assert abs(use @ parts.shared) > 1
    full, _ = swap_projection(here, -here, readout)
    np.testing.assert_allclose(here + parts.difference + parts.shared, full)


def test_parts_need_two_independent_readings():
    with pytest.raises(ValueError, match="rank 1"):
        split_swap(np.zeros(2), np.ones(2), np.array([[1.0, 0.0], [2.0, 0.0]]))


def test_a_swap_effect_keeps_its_sign():
    assert swap_effect((0.9, 0.1), (0.1, 0.9)) == pytest.approx(-0.8)


def test_exchange_moves_the_line_to_the_partner_and_nothing_else():
    a, b, line = rng.normal(size=(3, 16))
    new, unit = a + exchange(a, b, line), line / np.linalg.norm(line)
    assert new @ unit == pytest.approx(b @ unit)
    rest = np.eye(16) - np.outer(unit, unit)
    np.testing.assert_allclose(rest @ new, rest @ a, atol=1e-12)
    np.testing.assert_allclose(exchange(a, b, -5 * line), exchange(a, b, line), atol=1e-12)
    with pytest.raises(ValueError, match="no direction"):
        exchange(a, b, np.zeros(16))
