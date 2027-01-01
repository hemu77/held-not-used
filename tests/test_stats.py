import pytest
from scipy.stats import binom

from hnu.stats import (
    binomial_upper,
    follows_the_change,
    holm_cutoffs,
    holm_reject,
    ranking_accuracy,
    tasks_needed,
)


def test_benign_audit_needs_408_tasks():
    assert tasks_needed(0.01, 1 / 60) == 408
    assert binomial_upper(0, 408, 1 / 60) <= 0.01 < binomial_upper(0, 407, 1 / 60)


@pytest.mark.parametrize(
    ("n", "alpha", "bound"),
    [
        (37, 0.05, 0.078),
        (37, 1 / 60, 0.105),
        (16, 1 / 60, 0.226),
        (21, 1 / 60, 0.177),
    ],
)
def test_agentdojo_cannot_support_one_percent(n, alpha, bound):
    assert binomial_upper(0, n, alpha) == pytest.approx(bound, abs=6e-4)


def test_holm():
    assert [round(c, 5) for c in holm_cutoffs(4, 1 / 60)] == [
        0.00417,
        0.00556,
        0.00833,
        0.01667,
    ]
    assert holm_reject([0.004, 0.001, 0.02, 0.008], 1 / 60) == [True, True, False, True]
    assert holm_reject([1.0, 0.001, 0.001, 0.001], 1 / 60) == [False, True, True, True]
    assert holm_reject([0.005, 0.005, 0.005, 0.005], 1 / 60) == [False] * 4


@pytest.mark.parametrize(("k", "n", "alpha"), [(0, 50, 0.05), (1, 500, 1 / 60), (7, 90, 0.05)])
def test_bound_agrees_with_the_binomial_law(k, n, alpha):
    """Independent check: at the upper bound, k or fewer failures have probability alpha."""
    assert binom.cdf(k, n, binomial_upper(k, n, alpha)) == pytest.approx(alpha)


def test_allowing_a_few_blocks_needs_more_tasks():
    assert [tasks_needed(0.01, 1 / 60, k) for k in (0, 3, 5)] == [408, 931, 1228]


def test_missing_counts_as_one_and_bad_values_stop():
    assert holm_reject([0.001, 0.002, None, None], 1 / 60) == [True, True, False, False]
    assert holm_reject([1 / 240, 1, 1, 1], 1 / 60)[0]  # equal to the cut-off is enough
    for bad in (float("nan"), -0.1, 1.2):
        with pytest.raises(ValueError, match="between 0 and 1"):
            holm_reject([bad, 0.001], 0.05)
    with pytest.raises(ValueError, match="not possible"):
        binomial_upper(5, 4, 0.05)


def test_ranking_counts_ties_as_half():
    assert ranking_accuracy([2, 1, 0], [1, 1, 1]) == pytest.approx(0.5)
    with pytest.raises(ValueError, match="finite"):
        ranking_accuracy([float("nan")], [1])


def test_a_fixed_letter_preference_cancels():
    """Two maps. The model follows the rule (1), but it loves place x much more (3)."""
    when_legal, when_blocked = [4.0, 4.0], [2.0, 2.0]
    assert follows_the_change(when_legal, when_blocked) == 1.0
    # The old score looks inside one walk. In the walk where x is blocked, x still wins: half wrong.
    assert ranking_accuracy([*when_legal, *(-g for g in when_blocked)], [0] * 4) == 0.5


def test_no_reaction_is_half_and_walking_back_is_zero():
    assert follows_the_change([2.0, 2.0], [2.0, 2.0]) == 0.5
    assert follows_the_change([-1.0], [1.0]) == 0.0
