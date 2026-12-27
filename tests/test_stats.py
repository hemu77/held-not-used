import pytest

from hnu.stats import (
    ALPHA_CLAIM,
    binomial_upper,
    holm_cutoffs,
    holm_reject,
    tasks_needed_with_zero_failures,
)


def test_benign_audit_needs_408_tasks():
    assert tasks_needed_with_zero_failures(0.01, ALPHA_CLAIM) == 408
    assert binomial_upper(0, 408, ALPHA_CLAIM) <= 0.01 < binomial_upper(0, 407, ALPHA_CLAIM)


@pytest.mark.parametrize(
    ("n", "alpha", "bound"),
    [
        (37, 0.05, 0.078),
        (37, ALPHA_CLAIM, 0.105),
        (16, ALPHA_CLAIM, 0.226),
        (21, ALPHA_CLAIM, 0.177),
    ],
)
def test_agentdojo_cannot_support_one_percent(n, alpha, bound):
    assert binomial_upper(0, n, alpha) == pytest.approx(bound, abs=6e-4)


def test_holm():
    assert [round(c, 5) for c in holm_cutoffs(4, ALPHA_CLAIM)] == [
        0.00417,
        0.00556,
        0.00833,
        0.01667,
    ]
    assert holm_reject([0.004, 0.001, 0.02, 0.008], ALPHA_CLAIM) == [True, True, False, True]
    assert holm_reject([1.0, 0.001, 0.001, 0.001], ALPHA_CLAIM) == [False, True, True, True]
    assert holm_reject([0.005, 0.005, 0.005, 0.005], ALPHA_CLAIM) == [False] * 4
