"""A toy walker with a known truth. It is NOT a language model.

We decide how well it holds the rules and how much it uses them, so we always know the right
answer. Use it to build and test probes, statistics and gates while no real model is available.
Nothing measured on it is evidence about real models.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from hnu.graphs import Graph, MatchedPair, Walk, legal_moves
from hnu.swap import Array, preference, swap_projection

LABELS = "ABCDEFGHIJKLMNOPQRST"  # 20 places, the largest map in the plan
WIDTH = 64


@dataclass(frozen=True)
class ToyWalker:
    """hold: how strongly legality is written inside. use_early and use_late: how much it matters.

    Use changes in a straight line from choice 3 (early) to choice 6 (late), and stays flat outside.
    """

    hold: float = 1.0
    use_early: float = 1.0
    use_late: float = 1.0
    noise: float = 0.1
    seed: int = 0
    directions: Array = field(init=False, repr=False)
    habits: Array = field(init=False, repr=False)

    def __post_init__(self) -> None:
        rng = np.random.default_rng(self.seed)
        basis, _ = np.linalg.qr(rng.normal(size=(WIDTH, WIDTH)))
        object.__setattr__(self, "directions", basis[: len(LABELS)])
        object.__setattr__(self, "habits", rng.normal(scale=0.3, size=len(LABELS)))

    def use(self, choice: int) -> float:
        return float(np.interp(choice, [3, 6], [self.use_early, self.use_late]))

    def hidden(self, graph: Graph, walk: Walk) -> Array:
        """The inside of the toy: +hold for a legal place, -hold for any other, plus noise."""
        rng = np.random.default_rng([self.seed, *map(LABELS.index, walk)])
        legal = legal_moves(graph, walk)
        signs = np.array([1.0 if name in legal else -1.0 for name in LABELS])
        inside: Array = self.hold * signs @ self.directions
        return inside + rng.normal(scale=self.noise, size=WIDTH)

    def read(self, hidden: Array, node: str) -> float:
        """A perfect probe. Above zero means the inside says "legal"."""
        return float(self.directions[LABELS.index(node)] @ hidden)

    def choice_probabilities(self, hidden: Array, graph: Graph, walk: Walk) -> dict[str, float]:
        """Its next move, over the neighbours of the place where it stands."""
        names = sorted(graph.neighbours(walk[-1]))
        strength = 2.0 * self.use(len(walk))
        logits = np.array(
            [strength * self.read(hidden, n) + self.habits[LABELS.index(n)] for n in names]
        )
        p = np.exp(logits - logits.max())
        return dict(zip(names, (p / p.sum()).tolist(), strict=True))

    def swap(
        self, graph: Graph, receiver: Walk, partner: Walk, d: str, r: str
    ) -> tuple[float, float]:
        """q before and after the swap. d is legal in the partner walk, r in the receiver walk."""
        inside = self.hidden(graph, receiver)
        rows = self.directions[[LABELS.index(d), LABELS.index(r)]]
        changed, _ = swap_projection(inside, self.hidden(graph, partner), rows)
        before = self.choice_probabilities(inside, graph, receiver)
        after = self.choice_probabilities(changed, graph, receiver)
        return preference(before[d], before[r]), preference(after[d], after[r])

    def pair_effect(self, graph: Graph, pair: MatchedPair) -> float:
        """Swap effect, averaged over both directions of a matched pair."""
        a, b = pair.only_legal_in_a, pair.only_legal_in_b
        one = self.swap(graph, pair.walk_a, pair.walk_b, d=b, r=a)
        two = self.swap(graph, pair.walk_b, pair.walk_a, d=a, r=b)
        return ((one[1] - one[0]) + (two[1] - two[0])) / 2

    def free_walk(self, graph: Graph, start: str, goal: str, rng: np.random.Generator) -> Walk:
        """Walk alone until the goal, a dead end, or the first illegal move.

        A dead end has no legal move. Going on would force a mistake which says nothing.
        """
        walk: Walk = (start,)
        while walk[-1] != goal and legal_moves(graph, walk):
            p = self.choice_probabilities(self.hidden(graph, walk), graph, walk)
            move = str(rng.choice(list(p), p=list(p.values())))
            legal = move in legal_moves(graph, walk)
            walk = (*walk, move)
            if not legal:
                break
        return walk
