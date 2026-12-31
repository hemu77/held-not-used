from itertools import combinations

import pytest

from hnu.graphs import Graph, lag, legal_moves, matched_pairs, null_pairs, walks
from hnu.stats import ranking_accuracy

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


def test_a_walk_stops_at_the_goal():
    pairs = matched_pairs(EXAMPLE, "A", 3, goal="G")
    assert [{p.walk_a, p.walk_b} for p in pairs] == [{("A", "B", "C"), ("A", "D", "C")}]
    assert not any("G" in w for k in range(4) for w in walks(EXAMPLE, "A", k, goal="G"))


def test_choice_six_needs_eight_places():
    """Six visited places, one more which is legal, and the goal."""
    for size, found in ((7, False), (8, True)):
        names = "ABCDEFGH"[:size]
        full = Graph.from_edges(combinations(names, 2))
        assert bool(matched_pairs(full, "A", 6, goal=names[-1])) is found


def test_the_neighbour_shortcut_fools_accuracy_but_not_ranking():
    """The trap behind D-024. This probe knows only the map, nothing about the walk."""
    edges = ["AB", "AD", "BC", "DC", "CX", "BE", "DE", "EF", "BF", "DF", "AH", "HI", "IB", "ID"]
    graph = Graph.from_edges([(e[0], e[1]) for e in edges] + [("X", f"leaf{i}") for i in range(11)])
    hits, legal_scores, blocked_scores = {True: [], False: []}, [], []
    for a, b in (("ABC", "D"), ("ADC", "B"), ("ABEF", "D"), ("ADEF", "B")):
        walk = tuple(a)
        legal, near = legal_moves(graph, walk), graph.neighbours(walk[-1])
        for node in set(graph.nodes) - {walk[-1]}:
            hits[node in legal].append((node in near) == (node in legal))
        legal_scores.append(float(b in near))
        blocked_scores.append(float(a[1] in near))
    accuracy = sum(sum(h) / len(h) for h in hits.values()) / 2
    assert round(accuracy, 3) == 0.957
    assert ranking_accuracy(legal_scores, blocked_scores) == 0.5


def test_null_pairs_do_not_exist_at_choice_three():
    full = Graph.from_edges(combinations("ABCDEF", 2))
    assert null_pairs(full, "A", 3) == []
    pairs = null_pairs(full, "A", 4)
    assert pairs
    assert all(legal_moves(full, a) == legal_moves(full, b) and a[-1] == b[-1] for a, b in pairs)


def test_a_place_has_no_road_to_itself():
    with pytest.raises(ValueError, match="self-loops"):
        Graph.from_edges([("A", "A")])
