"""Graphs, walks, legal moves and matched pairs.

A walk is a tuple of node labels starting at the start node. "Choice k" is the k-th move
after the start node, so a walk with n nodes is waiting to make choice n.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import combinations, product

Walk = tuple[str, ...]


@dataclass(frozen=True)
class Graph:
    nodes: tuple[str, ...]
    edges: frozenset[frozenset[str]]

    @classmethod
    def from_edges(cls, edges: Iterable[tuple[str, str]], nodes: Iterable[str] = ()) -> Graph:
        es = frozenset(frozenset(e) for e in edges)
        if any(len(e) != 2 for e in es):
            raise ValueError("self-loops are not allowed")
        return cls(tuple(sorted(set(nodes).union(*es) if es else set(nodes))), es)

    def neighbours(self, node: str) -> frozenset[str]:
        return frozenset(o for e in self.edges if node in e for o in e if o != node)


def legal_moves(graph: Graph, walk: Walk) -> frozenset[str]:
    """Neighbours of the current node that the walk has not visited yet."""
    return graph.neighbours(walk[-1]) - set(walk)


def walks(graph: Graph, start: str, n_moves: int, goal: str | None = None) -> Iterator[Walk]:
    """Every legal walk with exactly n_moves moves which still has a choice to make.

    A walk ends at the goal, so no walk here has the goal inside it.
    """
    stack: list[Walk] = [(start,)]
    while stack:
        w = stack.pop()
        if len(w) == n_moves + 1:
            yield w
            continue
        stack.extend((*w, n) for n in sorted(legal_moves(graph, w) - {goal}, reverse=True))


def lag(walk: Walk, node: str) -> int:
    """How many steps ago `node` was visited. The node just before the current one has lag 1."""
    return len(walk) - 1 - walk.index(node)


@dataclass(frozen=True)
class MatchedPair:
    """Two walks to the same place whose legal moves differ by one node each way."""

    walk_a: Walk
    walk_b: Walk
    only_legal_in_a: str
    only_legal_in_b: str

    @property
    def choice(self) -> int:
        return len(self.walk_a)

    @property
    def lags(self) -> tuple[int, int]:
        """Lag of each exchanged node in the walk where it is illegal."""
        return lag(self.walk_b, self.only_legal_in_a), lag(self.walk_a, self.only_legal_in_b)


def _by_place_and_legal(
    graph: Graph, start: str, choice: int, goal: str | None
) -> dict[str, dict[frozenset[str], list[Walk]]]:
    """Walks grouped by where they stand and what is legal there. Avoids comparing all walks."""
    groups: dict[str, dict[frozenset[str], list[Walk]]] = defaultdict(lambda: defaultdict(list))
    for walk in walks(graph, start, choice - 1, goal):
        groups[walk[-1]][legal_moves(graph, walk)].append(walk)
    return groups


def matched_pairs(
    graph: Graph, start: str, choice: int, goal: str | None = None
) -> list[MatchedPair]:
    """Unordered matched pairs at a choice. Always give the goal for real maps."""
    return [
        MatchedPair(a, b, next(iter(la - lb)), next(iter(lb - la)))
        for by_legal in _by_place_and_legal(graph, start, choice, goal).values()
        for la, lb in combinations(by_legal, 2)
        if len(la - lb) == 1 and len(lb - la) == 1
        for a, b in product(by_legal[la], by_legal[lb])
    ]


def null_pairs(
    graph: Graph, start: str, choice: int, goal: str | None = None
) -> list[tuple[Walk, Walk]]:
    """Two histories to the same place with the same legal moves, at least one. Never at choice 3.

    At choice 3 the two walks differ only in the one place before, and that place is blocked in one
    walk and free in the other. Use a sham swap there (decision D-027).
    """
    return [
        pair
        for by_legal in _by_place_and_legal(graph, start, choice, goal).values()
        for legal, same in by_legal.items()
        if legal
        for pair in combinations(same, 2)
    ]
