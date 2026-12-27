"""Graphs, walks, legal moves and matched pairs.

A walk is a tuple of node labels starting at the start node. "Choice k" is the k-th move
after the start node, so a walk with n nodes is waiting to make choice n.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from itertools import combinations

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


def walks(graph: Graph, start: str, n_moves: int) -> Iterator[Walk]:
    """Every legal walk with exactly n_moves moves."""
    stack: list[Walk] = [(start,)]
    while stack:
        w = stack.pop()
        if len(w) == n_moves + 1:
            yield w
            continue
        stack.extend((*w, n) for n in sorted(legal_moves(graph, w), reverse=True))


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


def matched_pairs(graph: Graph, start: str, choice: int) -> list[MatchedPair]:
    """Unordered matched pairs at a choice (plan section 4.1)."""
    out = []
    for a, b in combinations(walks(graph, start, choice - 1), 2):
        if a[-1] != b[-1]:
            continue
        la, lb = legal_moves(graph, a), legal_moves(graph, b)
        if len(la) == len(lb) and len(la - lb) == 1 and len(lb - la) == 1:
            out.append(MatchedPair(a, b, next(iter(la - lb)), next(iter(lb - la))))
    return out
