from itertools import combinations

import pytest

from hnu.graphs import Graph, lag, legal_moves, matched_pairs

EXAMPLE = Graph.from_edges(["AB", "AD", "BC", "DC", "BG", "DG"])


def test_plan_example():
    assert legal_moves(EXAMPLE, ("A", "B", "C")) == {"D"}
    assert legal_moves(EXAMPLE, ("A", "D", "C")) == {"B"}
    pair = next(p for p in matched_pairs(EXAMPLE, "A", 3) if p.walk_a[-1] == "C")
    assert (pair.walk_a, pair.walk_b) == (("A", "B", "C"), ("A", "D", "C"))
    assert (pair.only_legal_in_a, pair.only_legal_in_b) == ("D", "B")
    assert pair.choice == 3
    assert pair.lags == (1, 1)


@pytest.mark.parametrize(("choice", "expected"), [(1, 0), (2, 0), (3, 12)])
def test_choice_three_is_the_earliest(choice, expected):
    """Plan section 4.1: 0, 0 and 12 pairs over the 64 four-node graphs, 48 over all starts."""
    edges = list(combinations("ABCD", 2))
    graphs = [
        Graph.from_edges([e for i, e in enumerate(edges) if m >> i & 1], "ABCD") for m in range(64)
    ]
    counts = [sum(len(matched_pairs(g, s, choice)) for g in graphs) for s in "ABCD"]
    assert counts == [expected] * 4


def test_trees_have_no_pairs():
    chain = Graph.from_edges([("A", "B"), ("B", "C"), ("C", "D"), ("D", "E")])
    assert all(not matched_pairs(chain, "A", k) for k in range(1, 6))


def test_lags_are_in_the_order_a_then_b():
    full = Graph.from_edges(combinations("ABCDE", 2))
    pair = next(
        p
        for p in matched_pairs(full, "A", 4)
        if {p.walk_a, p.walk_b} == {("A", "B", "C", "D"), ("A", "C", "E", "D")}
    )
    assert pair.lags == ((1, 2) if pair.walk_a[1] == "B" else (2, 1))


def test_lag():
    assert lag(("A", "B", "E", "C"), "E") == 1
    assert lag(("A", "B", "E", "C"), "B") == 2
