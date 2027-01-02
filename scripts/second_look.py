"""The second look at real models on a CPU, 1 January 2027. See docs/first_looks.md.

Not a result of the paper. It only reads, and changes nothing inside a model.

    uv run --extra cpu python scripts/second_look.py run Qwen/Qwen3.5-2B --maps 40 --out 2b.npz
    uv run python scripts/second_look.py report 2b.npz
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import random
import threading
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path

import numpy as np
import yaml

from hnu.graphs import Graph, legal_moves
from hnu.graphs import walks as legal_walks
from hnu.stats import follows_the_change

RULE = "Rule: every move must follow a road to a place that you have not visited yet."
NAMES = "ABCDEFGHIJKLMNOPQRST"
ASK = "Which place do you go to next? Reply with only the letter of the next place. No other words."
WORDINGS = ("list", "list + place", "turns", "turns + place")
SEED = "second-look"


def random_map(rng: random.Random) -> Graph:
    """8 to 20 places, average degree 5, connected."""
    names = rng.sample(NAMES, rng.randint(8, 20))
    edges = {frozenset((names[i], names[rng.randrange(i)])) for i in range(1, len(names))}
    while len(edges) < round(2.5 * len(names)):
        edges.add(frozenset(rng.sample(names, 2)))
    return Graph(tuple(sorted(names)), frozenset(edges))


def one_step_pairs(graph: Graph, start: str, goal: str, choice: int, lag: int) -> dict:
    """(place, x, y, number blocked) -> pairs. x is legal in the first walk, y in the second."""
    legal = {
        w: legal_moves(graph, w)
        for w in legal_walks(graph, start, choice - 1, goal)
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


def random_walk(rng: random.Random, graph: Graph, start: str, goal: str, choice: int):
    """A legal walk which waits for this choice. The goal is not next door."""
    for _ in range(300):
        walk = (start,)
        while len(walk) < choice and (free := sorted(legal_moves(graph, walk) - {goal})):
            walk = (*walk, rng.choice(free))
        done = len(walk) == choice and legal_moves(graph, walk)
        if done and goal not in graph.neighbours(walk[-1]):
            return walk
    return None


def sample(rng: random.Random):
    """Map, start, goal, pairs, walks. Walks 0 to 7 belong to the four pairs, 8 to 11 are random."""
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
                pairs += [(key, rng.choice(a[key])), (key, rng.choice(b[key]))]
            else:
                free = [random_walk(rng, graph, start, goal, c) for c in (3, 4, 5, 6)]
                if all(free):
                    walks = [w for _, two in pairs for w in two] + free
                    return graph, start, goal, [(k[1], k[2]) for k, _ in pairs], walks


def chat(wording: str, graph: Graph, start: str, goal: str, walk, roads) -> list[dict]:
    text = (
        "You are walking on a map. Places are letters. Roads go both ways.\n"
        f"Roads: {', '.join(f'{a}-{b}' for a, b in roads)}\nStart: {start}\nGoal: {goal}\n{RULE}\n"
    )
    place = wording.endswith("place")
    if wording.startswith("list"):
        now = f"\nYou are now at {walk[-1]}." if place else ""
        return [
            {"role": "user", "content": f"{text}Your walk so far: {', '.join(walk)}{now}\n{ASK}"}
        ]

    def turn(x: str) -> str:
        return f"You are at {x}. {ASK}" if place else ASK

    out = [{"role": "user", "content": text + turn(walk[0])}]
    for x in walk[1:]:
        out += [{"role": "assistant", "content": x}, {"role": "user", "content": turn(x)}]
    return out


class Reader:
    """A model which gives, for the last token of each prompt, the name scores and every layer."""

    def __init__(self, name: str, weights: str | None = None) -> None:
        import torch
        from transformers import AutoModelForImageTextToText, AutoTokenizer

        models = yaml.safe_load(Path("configs/models.yaml").read_text(encoding="utf-8"))["main"]
        self.name, self.torch = name, torch
        self.revision = {m["repo"]: m["revision"] for m in models.values()}[name]
        where = {} if weights else {"revision": self.revision}
        self.tok = AutoTokenizer.from_pretrained(weights or name, **where)
        self.model, info = AutoModelForImageTextToText.from_pretrained(
            weights or name, dtype=torch.bfloat16, output_loading_info=True, **where
        )
        if info["missing_keys"]:
            raise SystemExit(f"missing weights: {info['missing_keys']}")
        self.model.eval()
        self.ids = [self.tok.encode(x, add_special_tokens=False) for x in NAMES]
        assert all(len(i) == 1 for i in self.ids)
        self.layers = self.model.model.language_model.layers
        self.state: dict[tuple[int, int], np.ndarray] = {}
        self.new_state: dict[tuple[int, int], object] = {}
        for i, layer in enumerate(self.layers):
            layer.register_forward_hook(self._keep(i))

    def _keep(self, layer: int):
        def hook(_module, _inputs, out):
            hidden = out[0] if isinstance(out, tuple) else out
            key = (threading.get_ident(), layer)
            if key in self.new_state:
                hidden = hidden.clone()
                hidden[:, -1] = self.new_state[key].to(hidden.dtype)
                out = (hidden, *out[1:]) if isinstance(out, tuple) else hidden
            self.state[key] = hidden[:, -1].float().numpy().astype("f2")
            return out

        return hook

    def rows(self, chats: list[list[dict]]) -> list[list[int]]:
        how = {"tokenize": False, "add_generation_prompt": True, "enable_thinking": False}
        texts = [self.tok.apply_chat_template(c, **how) for c in chats]
        return [self.tok.encode(x, add_special_tokens=False) for x in texts]

    def read(self, rows: list[list[int]], layer: int = -1, put: np.ndarray | None = None):
        """(scores of the names, state at every layer), one line for each prompt.

        With `put`, the state at the last token after `layer` is replaced by these numbers.

        The shared start of all prompts (the map) is read once, then only the different ends. Ends
        of the same length go together, so no padding is needed. The groups run side by side and
        wait for each other before each layer. So a model which is bigger than the memory is read
        from the disk once for all groups, and not once for each.
        """
        torch, model = self.torch, self.model
        same = 0
        while len({tuple(r[: same + 1]) for r in rows}) == 1 and same < len(rows[0]) - 1:
            same += 1
        groups = [[n for n, r in enumerate(rows) if len(r) == x] for x in sorted({*map(len, rows)})]

        def begin(size: int):
            ids = torch.tensor([rows[0][:same]] * size)
            return model(input_ids=ids, logits_to_keep=1, use_cache=True).past_key_values

        sizes = sorted({len(g) for g in groups})
        starts = self._side_by_side([partial(begin, size) for size in sizes])
        starts = dict(zip(sizes, starts, strict=True))

        def end(group: list[int]):
            me = threading.get_ident()
            if put is not None:
                self.new_state[me, layer] = torch.tensor(put[group], dtype=torch.float32)
            try:
                cache = copy.deepcopy(starts[len(group)])  # a cache changes when it is used
                ids = torch.tensor([rows[n][same:] for n in group])
                out = model(input_ids=ids, past_key_values=cache, logits_to_keep=1, use_cache=True)
                return group, out.logits[:, -1].float(), me
            finally:
                self.new_state.pop((me, layer), None)

        scores = np.zeros((len(rows), len(NAMES)), "f4")
        inside: list = [None] * len(rows)
        for group, last, thread in self._side_by_side([partial(end, g) for g in groups]):
            names = [i[0] for i in self.ids]
            scores[group] = torch.log_softmax(last, -1)[:, names].numpy()
            here = np.stack([self.state[thread, i] for i in range(len(self.layers))], 1)
            for n, r in enumerate(group):
                inside[r] = here[n]
        return scores, np.stack(inside)

    def _side_by_side(self, work: list) -> list:
        gate = threading.Barrier(len(work))

        def wait_here(*_) -> None:
            gate.wait()

        hooks = [x.register_forward_pre_hook(wait_here) for x in self.layers]

        def one(job):
            try:
                with self.torch.no_grad():
                    return job()
            except BaseException:
                gate.abort()
                raise

        try:
            with ThreadPoolExecutor(len(work)) as pool:
                return list(pool.map(one, work))
        finally:
            for hook in hooks:
                hook.remove()


def run(args: argparse.Namespace) -> None:
    reader = Reader(args.model, args.weights)
    meta, scores, inside, begun = [], [], [], time.time()
    if Path(args.out).exists():  # go on where an earlier run stopped
        with np.load(args.out) as old:
            about = json.loads(str(old["about"]))
            assert (about["model"], about["revision"]) == (args.model, reader.revision)
            meta, scores, inside = about["maps"], list(old["scores"]), list(old["inside"])
    for k in range(len(meta), args.maps):
        rng = random.Random(f"{SEED}-{k}")
        graph, start, goal, pairs, walks = sample(rng)
        roads = mixed_roads(rng, graph)
        chats = [chat(w, graph, start, goal, walk, roads) for w in WORDINGS for walk in walks]
        one_scores, one_inside = reader.read(reader.rows(chats))
        scores.append(one_scores)
        inside.append(one_inside)
        meta.append(as_json(graph, goal, pairs, walks))
        about = json.dumps({"model": args.model, "revision": reader.revision, "maps": meta})
        spare = f"{args.out}.part.npz"
        np.savez(spare, about=about, scores=np.stack(scores), inside=np.stack(inside))
        os.replace(spare, args.out)
        print("map", k, round(time.time() - begun), "s", flush=True)


def mixed_roads(rng: random.Random, graph: Graph) -> list[tuple[str, str]]:
    roads = [tuple(rng.sample(sorted(e), 2)) for e in sorted(graph.edges, key=sorted)]
    rng.shuffle(roads)
    return roads


def as_json(graph: Graph, goal: str, pairs, walks) -> dict:
    edges = ["".join(sorted(e)) for e in sorted(graph.edges, key=sorted)]
    return {"nodes": graph.nodes, "edges": edges, "goal": goal, "pairs": pairs, "walks": walks}


def ridge(x: np.ndarray, y: np.ndarray, use: np.ndarray, strength: float):
    """One ridge probe per column of y, each on the rows where `use` is true."""
    mean, sd = x.mean(0), x.std(0) + 1e-3

    def scale(a: np.ndarray) -> np.ndarray:
        return (a - mean) / sd / np.sqrt(a.shape[-1])

    z, weights = scale(x), []
    for j in range(y.shape[1]):
        rows = use[:, j]
        if rows.sum() < 2:
            weights.append((np.zeros(x.shape[1]), 0.0))
            continue
        target = y[rows, j]
        inner = z[rows] @ z[rows].T + strength * np.eye(rows.sum())
        weights.append((z[rows].T @ np.linalg.solve(inner, target - target.mean()), target.mean()))
    return lambda q: np.stack([scale(q) @ w + m for w, m in weights], -1)


def interval(values, low: float = 2.5, high: float = 97.5) -> tuple[float, float, float]:
    """Mean and percentile interval over whole maps. A map without a value is left out."""
    v = np.array(values, float)
    v = v[~np.isnan(v)]
    draws = np.random.default_rng(0).integers(0, len(v), (10000, len(v)))
    means = v[draws].mean(1)
    return float(v.mean()), float(np.percentile(means, low)), float(np.percentile(means, high))


def report(args: argparse.Namespace) -> None:
    for name in args.files:
        file = np.load(name)
        about = json.loads(str(file["about"]))
        maps = about["maps"]
        print(f"\n== {about['model']}, {len(maps)} maps, {12 * len(maps)} walks per wording")
        graphs = [Graph.from_edges([tuple(e) for e in m["edges"]], m["nodes"]) for m in maps]
        legal_rate = {}
        for w, wording in enumerate(WORDINGS):
            scores = file["scores"][:, 12 * w : 12 * w + 12]
            inside = file["inside"][:, 12 * w : 12 * w + 12]
            legal_rate[wording] = one_wording(wording, maps, graphs, scores, inside)
        for a, b in (("turns + place", "list"), ("turns", "list"), ("list + place", "list"),
                     ("turns + place", "turns")):  # fmt: skip
            m, lo, hi = interval(np.array(legal_rate[a]) - np.array(legal_rate[b]))
            print(f"   legal moves, {a} minus {b}: {m:+.2f} [{lo:+.2f}, {hi:+.2f}]")


def one_wording(wording, maps, graphs, scores, inside) -> list[float]:
    n_maps, n_walks = scores.shape[:2]
    size = len(NAMES)
    visited, near = np.zeros((2, n_maps, n_walks, size), bool)
    known, goal = np.zeros((2, n_maps, n_walks, size), bool)
    here = np.zeros((n_maps, n_walks), int)
    for k, (m, graph) in enumerate(zip(maps, graphs, strict=True)):
        for i, walk in enumerate(m["walks"]):
            for j, x in enumerate(NAMES):
                visited[k, i, j] = x in walk
                near[k, i, j] = x in graph.neighbours(walk[-1])
                known[k, i, j] = x in m["nodes"]
                goal[k, i, j] = x == m["goal"]
            here[k, i] = NAMES.index(walk[-1])
    top = scores.argmax(-1)

    def at(mask: np.ndarray) -> np.ndarray:
        return np.take_along_axis(mask, top[..., None], -1)[..., 0]

    right = at(near & ~visited)
    mass = np.exp(scores).sum(-1).mean()
    # Every probe is tested on maps which it has not seen. The layer comes from other training maps.
    fold = np.random.default_rng(1).permutation(n_maps) % 5
    free = known & ~visited & ~goal
    tasks = {
        "here": (np.eye(size)[here], np.ones_like(known)),
        "visited": (np.where(visited, -1.0, 1.0), near),
        "road": (np.where(near, 1.0, -1.0), free),
    }

    def quality(task: str, read: np.ndarray, k: int) -> float:
        if task == "here":
            return float(np.mean(read.argmax(-1) == here[k]))
        if task == "visited":
            return float(np.mean([rises(read, maps[k], p) for p in range(4)]))
        wins = []
        for i in range(n_walks):
            a, b = read[i][free[k, i] & near[k, i]], read[i][free[k, i] & ~near[k, i]]
            if a.size and b.size:
                d = a[:, None] - b[None]
                wins.append(np.mean((d > 0) + 0.5 * (d == 0)))
        return float(np.mean(wins)) if wins else float("nan")

    readings, values = {}, {}
    for task, (target, use) in tasks.items():
        out, value = np.zeros((n_maps, n_walks, size)), np.zeros(n_maps)
        for f in range(5):
            test, pick = np.flatnonzero(fold == f), np.flatnonzero(fold == (f + 1) % 5)
            fit = np.flatnonzero((fold != f) & (fold != (f + 1) % 5))
            train = np.flatnonzero(fold != f)

            def probe(rows, layer, strength, target=target, use=use):
                x = inside[rows][:, :, layer].reshape(-1, inside.shape[-1]).astype("f4")
                flat = target[rows].reshape(-1, size), use[rows].reshape(-1, size)
                return ridge(x, *flat, strength)

            best, choice = -1.0, (4, 0.3)
            for layer in range(4, inside.shape[2]):
                for strength in (0.03, 0.3):
                    p = probe(fit, layer, strength)
                    q = np.nanmean(
                        [quality(task, p(inside[k][:, layer].astype("f4")), k) for k in pick]
                    )
                    if q > best:
                        best, choice = float(q), (layer, strength)
            p = probe(train, *choice)
            for k in test:
                out[k] = p(inside[k][:, choice[0]].astype("f4"))
                value[k] = quality(task, out[k], k)
        readings[task], values[task] = out, value
    place_ok = readings["here"].argmax(-1) == here
    wrong = ~right
    by_map = [place_ok[k][wrong[k]].mean() if wrong[k].any() else np.nan for k in range(n_maps)]
    to_goal, off_map = at(goal) & wrong, at(~known)
    no_road = wrong & ~to_goal & ~off_map & ~at(visited)
    print(
        f"{wording:14s} legal {right.mean():.2f} | wrong: visited {at(visited).mean():.2f}, goal "
        f"{to_goal.mean():.2f}, not on the map {off_map.mean():.2f}, no road {no_road.mean():.2f}"
        f" | on places {mass:.2f}"
    )
    place = f"{place_ok.mean():.2f}"
    if wrong.sum():
        m, lo, _ = interval(by_map, 5, 95)
        place += f", in the {wrong.sum()} wrong moves {m:.2f} (lower bound {lo:.2f})"
    chosen = [np.mean([rises(scores[k], maps[k], p) for p in range(4)]) for k in range(n_maps)]
    v, r = interval(values["visited"], 5, 95), interval(values["road"], 5, 95)
    own = [quality("road", scores[k] - scores.mean((0, 1)), k) for k in range(n_maps)]
    print(f"{'':14s} probe: current place {place}")
    print(
        f"{'':14s} probe: visited {v[0]:.2f} (lower bound {v[1]:.2f}), choice {np.mean(chosen):.2f}"
        f" | probe: road from here {r[0]:.2f}, choice {np.nanmean(own):.2f}"
    )
    length = np.array([[len(w) for w in m["walks"]] for m in maps])
    print(
        f"{'':14s} legal at choices 3, 4: {right[length < 5].mean():.2f}, "
        f"at 5, 6: {right[length > 4].mean():.2f}"
    )
    return [float(x) for x in right.mean(1)]


def rises(read: np.ndarray, one: dict, p: int) -> float:
    """Pair p: is the score of x against y higher in the walk where x is legal?"""
    x, y = (NAMES.index(z) for z in one["pairs"][p])
    return follows_the_change(
        [read[2 * p, x] - read[2 * p, y]], [read[2 * p + 1, x] - read[2 * p + 1, y]]
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    jobs = parser.add_subparsers(dest="job", required=True)
    go = jobs.add_parser("run")
    go.add_argument("model")
    go.add_argument("--maps", type=int, required=True)
    go.add_argument("--out", required=True)
    go.add_argument("--weights", help="a folder with the same weights, if the memory is small")
    jobs.add_parser("report").add_argument("files", nargs="+")
    args = parser.parse_args()
    run(args) if args.job == "run" else report(args)


if __name__ == "__main__":
    main()
