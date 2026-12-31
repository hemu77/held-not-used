"""The toy must behave exactly as planted, otherwise code built on it learns the wrong lesson."""

from itertools import combinations

import numpy as np
import pytest

from hnu.cli import example_map
from hnu.graphs import Graph, legal_moves, matched_pairs, walks
from hnu.toy import LABELS, ToyWalker

MAP = example_map()
PAIR = next(p for p in matched_pairs(MAP, "A", 3) if p.walk_a[-1] == "C")
FULL = Graph.from_edges(combinations("ABCDEFGH", 2))


def reading_accuracy(toy: ToyWalker, choice: int) -> float:
    right = [
        (toy.read(toy.hidden(FULL, w), n) > 0) == (n in legal_moves(FULL, w))
        for w in list(walks(FULL, "A", choice - 1))[:200]
        for n in FULL.nodes
    ]
    return float(np.mean(right))


def test_held_and_used_moves_the_choice():
    assert 0.8 < ToyWalker(use_early=1.0).pair_effect(MAP, PAIR) <= 1


def test_held_but_not_used_can_be_read_but_does_not_move():
    toy = ToyWalker(use_early=0.0, use_late=0.0)
    assert toy.pair_effect(MAP, PAIR) == pytest.approx(0)
    assert reading_accuracy(toy, 3) > 0.99


def test_not_held_cannot_be_read():
    assert reading_accuracy(ToyWalker(hold=0.0), 3) == pytest.approx(0.5, abs=0.05)


def test_use_falls_along_the_walk_while_reading_stays():
    """The pattern the paper looks for, planted on purpose."""
    toy = ToyWalker(use_early=1.0, use_late=0.1)
    six = Graph.from_edges([*combinations("ABCDEF", 2), ("F", "G"), ("G", "H"), ("G", "A")])
    effects = {}
    for choice in (3, 6):
        pairs = matched_pairs(six, "A", choice)[:100]
        assert len(pairs) >= 20
        effects[choice] = np.mean([toy.pair_effect(six, p) for p in pairs])
    assert effects[3] > effects[6] + 0.3
    assert reading_accuracy(toy, 3) == pytest.approx(reading_accuracy(toy, 6), abs=0.01)


def test_same_seed_same_toy_and_other_seed_differs():
    a, b, c = (ToyWalker(seed=s).hidden(MAP, ("A", "B")) for s in (1, 1, 2))
    np.testing.assert_array_equal(a, b)
    assert not np.allclose(a, c)


def test_a_walker_that_uses_the_rules_makes_fewer_mistakes():
    def mistakes(toy: ToyWalker) -> int:
        rng = np.random.default_rng(0)
        ends = [toy.free_walk(FULL, "A", "H", rng) for _ in range(300)]
        return sum(len(set(w)) < len(w) for w in ends)

    assert mistakes(ToyWalker()) < 60 < mistakes(ToyWalker(use_early=0, use_late=0))


def test_a_dead_end_stops_the_walk():
    alone = Graph.from_edges([("A", "B")], nodes="ABG")
    walk = ToyWalker().free_walk(alone, "A", "G", np.random.default_rng(0))
    assert walk == ("A", "B")
    assert len(LABELS) == 20


def test_a_weaker_signal_looks_like_less_use():
    """The trap behind decision D-013: reading stays perfect, use is 1, and q still falls."""
    strong, weak = ToyWalker(hold=1.0, use_early=1.0), ToyWalker(hold=0.35, use_early=1.0)
    assert reading_accuracy(strong, 3) == reading_accuracy(weak, 3) == 1
    assert round(strong.pair_effect(MAP, PAIR), 2) == 0.97
    assert round(weak.pair_effect(MAP, PAIR), 2) == 0.67


def test_use_changes_in_a_straight_line():
    toy = ToyWalker(use_early=1.0, use_late=0.4)
    assert [round(toy.use(k), 2) for k in (2, 3, 4, 5, 6, 7)] == [1.0, 1.0, 0.8, 0.6, 0.4, 0.4]
