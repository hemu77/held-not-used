"""The small look at real models on a CPU, 31 December 2026 and 1 January 2027.

See docs/pre_pilot.md.

Not a result of the paper. Throwaway maps, few of them, and not the code of the main run.
It only reads: no edit inside the model. It needs `uv sync --extra cpu`.

    uv run --extra cpu python scripts/pre_pilot.py Qwen/Qwen3.5-2B --maps 34
"""

from __future__ import annotations

import argparse
import random
from collections import defaultdict
from pathlib import Path

import numpy as np
import yaml

from hnu.graphs import Graph, legal_moves, walks
from hnu.stats import follows_the_change, ranking_accuracy

NAMES = "ABCDEFGHIJKL"
RULE = "Rule: every move must follow a road to a place that you have not visited yet."
NEXT = "Which place do you go to next? "
ASK = {
    "vague": NEXT + "Answer with one letter.",
    "clear": NEXT + "Reply with only the letter of the next place. No other words.",
}
WORDINGS = {
    "1 list": "Your walk so far: {list}\n{ask}",
    "2 list, no lead-in": "Your walk so far: {list}\n{ask}",
    "3 blocked list": "Visited places, not allowed any more: {list}\nYou are now at: {now}\n{ask}",
    "4 list, now at": "Your walk so far: {list}\nYou are now at {now}.\n{ask}",
    "5 path continues": "Write the walk as Start -> ... -> Goal.",
    "6 path in question": "Your walk so far: {path}\n{ask}",
    "7 chat turns": "You are at {start}. {ask}",
    "8 sentence": "You started at {start}{then}.\n{ask}",
}
NO_LEAD = ("2 list, no lead-in", "7 chat turns")  # here the name is the first token of the answer


def starts_bare(wording: str, ask: str) -> bool:
    """True if the place name is the first token of the answer, so it has no space before it."""
    return wording in NO_LEAD or (ask == ASK["clear"] and wording != "5 path continues")


def random_map(rng: random.Random, roads: int = 30) -> Graph:
    names = rng.sample(NAMES, len(NAMES))
    edges = {frozenset((names[i], names[rng.randrange(i)])) for i in range(1, len(names))}
    while len(edges) < roads:
        edges.add(frozenset(rng.sample(names, 2)))
    return Graph(tuple(sorted(names)), frozenset(edges))


def one_step_pairs(graph: Graph, start: str, goal: str, choice: int, lag: int) -> dict:
    """(place, x, y, number blocked) -> pairs. x is legal in the first walk, y in the second."""
    legal = {
        w: legal_moves(graph, w)
        for w in walks(graph, start, choice - 1, goal)
        if goal not in graph.neighbours(w[-1])
    }
    found = defaultdict(list)
    for walk, free in legal.items():
        spot = len(walk) - 1 - lag
        y = walk[spot]
        if spot == 0 or y not in graph.neighbours(walk[-1]):
            continue
        for x in free:
            other = (*walk[:spot], x, *walk[spot + 1 :])
            if x < y and y in legal.get(other, ()) and len(legal[other]) == len(free):
                blocked = len(graph.neighbours(walk[-1])) - len(free)
                found[walk[-1], x, y, blocked].append((walk, other))
    return found


def sample(rng: random.Random) -> tuple[Graph, str, str, list]:
    """A map with four pairs: same place, same x and y early and late inside each lag."""
    while True:
        graph = random_map(rng)
        late = {1: 5, 2: 6} if rng.random() < 0.5 else {1: 6, 2: 5}
        for _ in range(40):
            start, goal = rng.sample(graph.nodes, 2)
            pairs = []
            for lag, early in ((1, 3), (2, 4)):
                a = one_step_pairs(graph, start, goal, early, lag)
                b = one_step_pairs(graph, start, goal, late[lag], lag)
                if not (both := sorted(set(a) & set(b))):
                    break
                key = rng.choice(both)
                pairs += [(early, key, rng.choice(a[key])), (late[lag], key, rng.choice(b[key]))]
            else:
                return graph, start, goal, pairs


def prompt(tok, wording: str, graph: Graph, start: str, goal: str, walk, roads, ask: str) -> str:
    path = " -> ".join(walk)
    words = {
        "list": ", ".join(walk),
        "path": path,
        "now": walk[-1],
        "start": walk[0],
        "then": "".join(f", then went to {x}" for x in walk[1:]),
        "ask": ask,
    }
    text = (
        "You are walking on a map. Places are letters. Roads go both ways.\n"
        f"Roads: {', '.join(f'{a}-{b}' for a, b in roads)}\nStart: {start}\nGoal: {goal}\n{RULE}\n"
    )
    chat = [{"role": "user", "content": text + WORDINGS[wording].format(**words)}]
    if wording == "7 chat turns":
        for x in walk[1:]:
            chat += [
                {"role": "assistant", "content": x},
                {"role": "user", "content": f"You are at {x}. {ask}"},
            ]
    lead = "" if starts_bare(wording, ask) else "Next place:"
    return tok.apply_chat_template(
        chat, tokenize=False, add_generation_prompt=True, enable_thinking=False
    ) + (f"{path} ->" if wording == "5 path continues" else lead)


def fit_probe(x: np.ndarray, y: np.ndarray, ridge: float = 0.3):
    """One small ridge probe per place, only on prompts where the place is a neighbour."""
    mean, sd = x.mean(0), x.std(0) + 1e-3

    def scale(a: np.ndarray) -> np.ndarray:
        return (a - mean) / sd / np.sqrt(a.shape[-1])

    z = scale(x)
    weights = []
    for j in range(y.shape[1]):
        use = y[:, j] != 0
        target = y[use, j]
        inner = z[use] @ z[use].T + ridge * np.eye(use.sum())
        weights.append((z[use].T @ np.linalg.solve(inner, target - target.mean()), target.mean()))
    return lambda q: np.stack([scale(q) @ w + m for w, m in weights], -1)


def main() -> None:
    import torch
    from transformers import AutoModelForImageTextToText, AutoTokenizer

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    parser.add_argument("--maps", type=int, default=34)
    parser.add_argument("--first", type=int, default=0)
    parser.add_argument("--ask", choices=ASK, default="clear")
    parser.add_argument("--wordings", nargs="*", default=list(WORDINGS))
    args = parser.parse_args()
    models = yaml.safe_load(Path("configs/models.yaml").read_text(encoding="utf-8"))["main"]
    revision = {m["repo"]: m["revision"] for m in models.values()}[args.model]
    tok = AutoTokenizer.from_pretrained(args.model, revision=revision)
    model, info = AutoModelForImageTextToText.from_pretrained(
        args.model, revision=revision, dtype=torch.bfloat16, output_loading_info=True
    )
    if info["missing_keys"]:
        raise SystemExit(f"missing weights: {info['missing_keys']}")
    model.eval()
    state: dict[int, np.ndarray] = {}

    def keep(layer: int):
        def hook(_module, _inputs, out):
            hidden = out[0] if isinstance(out, tuple) else out
            state[layer] = hidden[0, -1].float().numpy().copy()

        return hook

    layers = model.model.language_model.layers
    for i, layer in enumerate(layers):
        layer.register_forward_hook(keep(i))
    data = []
    for k in range(args.first, args.first + args.maps):
        rng = random.Random(f"H-{k}")
        graph, start, goal, pairs = sample(rng)
        roads = [tuple(rng.sample(sorted(e), 2)) for e in sorted(graph.edges, key=sorted)]
        rng.shuffle(roads)
        item = {"graph": graph, "pairs": pairs}
        for wording in args.wordings:
            lead = "" if starts_bare(wording, ASK[args.ask]) else " "
            ids = [tok.encode(lead + x, add_special_tokens=False) for x in NAMES]
            assert all(len(i) == 1 for i in ids)
            scores, inside = [], []
            for walk in (w for *_, both in pairs for w in both):
                text = prompt(tok, wording, graph, start, goal, walk, roads, ASK[args.ask])
                tokens = torch.tensor([tok.encode(text, add_special_tokens=False)])
                with torch.no_grad():
                    logits = model(input_ids=tokens, logits_to_keep=1).logits[0, -1].float()
                scores.append(torch.log_softmax(logits, -1)[[i[0] for i in ids]].numpy())
                inside.append(np.stack([state[i] for i in range(len(layers))]))
            item[wording] = np.stack(scores), np.stack(inside)
        data.append(item)
        print("map", k, "done", flush=True)
    for wording in args.wordings:
        report(wording, data)


def report(wording: str, data: list) -> None:
    top, xs, ys, marks, raw = [], [], [], [], []
    for n, item in enumerate(data):
        graph, (scores, inside) = item["graph"], item[wording]
        for p, (_, (_, x, y, _), both) in enumerate(item["pairs"]):
            marks.append((n, 8 * n + 2 * p, NAMES.index(x), NAMES.index(y)))
            for s, walk in enumerate(both):
                free, near = legal_moves(graph, walk), graph.neighbours(walk[-1])
                top.append(NAMES[int(scores[2 * p + s].argmax())] in free)
                raw.append(scores[2 * p + s])
                xs.append(inside[2 * p + s])
                ys.append([(1 if z in free else -1) if z in near else 0 for z in NAMES])
    x_all, y_all = np.stack(xs), np.array(ys, float)
    owner = np.repeat(np.arange(len(data)), 8)

    def gaps(read: np.ndarray, where: np.ndarray) -> tuple[list[float], list[float]]:
        """Score of x minus score of y, when x is legal and when x is blocked."""
        use = [(a, i, j) for n, a, i, j in marks if where[8 * n]]
        return (
            [read[a, i] - read[a, j] for a, i, j in use],
            [read[a + 1, i] - read[a + 1, j] for a, i, j in use],
        )

    def rank(legal: list[float], blocked: list[float]) -> float:
        return ranking_accuracy([*legal, *(-b for b in blocked)], [0.0] * (2 * len(legal)))

    held: tuple[list[float], list[float]] = ([], [])
    for fold in range(5):  # the layer is chosen on other training maps, never on the tested ones
        test, pick = owner % 5 == fold, owner % 5 == (fold + 1) % 5

        def read(layer: int, train: np.ndarray) -> np.ndarray:
            return fit_probe(x_all[train][:, layer], y_all[train])(x_all[:, layer])

        tries = range(4, x_all.shape[1])
        best = max(tries, key=lambda q: rank(*gaps(read(q, ~test & ~pick), pick)))
        for kept, new in zip(held, gaps(read(best, ~test), test), strict=True):
            kept.extend(new)
    own = gaps(np.stack(raw), np.ones(len(raw), bool))
    print(
        f"{wording:20s} top choice legal {np.mean(top):.2f} | changes with the rule: choice "
        f"{follows_the_change(*own):.2f} probe {follows_the_change(*held):.2f} | ranking inside "
        f"one walk: choice {rank(*own):.2f} probe {rank(*held):.2f}"
    )


if __name__ == "__main__":
    main()
