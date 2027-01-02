"""The third look: change the inside, and a false note. 2 January 2027. See docs/first_looks.md.

Not a result of the paper. Small, to see if two experiments can work at all.

    uv run --extra cpu python scripts/third_look.py change Qwen/Qwen3.5-2B --maps 12 --out c.json
    uv run --extra cpu python scripts/third_look.py note Qwen/Qwen3.5-2B --maps 30 --out n.npz
"""

from __future__ import annotations

import argparse
import json
import random
import time
from pathlib import Path

import numpy as np

from hnu.graphs import Graph, legal_moves
from hnu.swap import exchange
from second_look import (
    NAMES,
    WORDINGS,
    Reader,
    as_json,
    chat,
    mixed_roads,
    random_map,
    random_walk,
    sample,
)

SEED = "fourth-look"
NOTES = ("none", "false", "true", "empty")


def one_map(k: int):
    rng = random.Random(f"{SEED}-{k}")
    graph, start, goal, pairs, walks = sample(rng)
    return rng, graph, start, goal, pairs, walks, mixed_roads(rng, graph)


def same_place_elsewhere(rng: random.Random, walk) -> list[dict]:
    """A good prompt on another map, with the same number of moves, standing at the same letter."""
    while True:
        graph = random_map(rng)
        if walk[-1] not in graph.nodes:
            continue
        start, goal = rng.sample(graph.nodes, 2)
        found = random_walk(rng, graph, start, goal, len(walk))
        if found and found[-1] == walk[-1]:
            roads = mixed_roads(rng, graph)
            return chat("turns + place", graph, start, goal, found, roads)


def best(scores: np.ndarray) -> list[str]:
    return [NAMES[int(i)] for i in scores.argmax(-1)]


def change(args: argparse.Namespace) -> None:
    """Put the state of the good wording into the run with the list, one layer at a time."""
    reader, begun, out = Reader(args.model, args.weights), time.time(), []
    depth = len(reader.layers)
    layers = sorted({round(depth * f) for f in (0.3, 0.45, 0.6, 0.7, 0.8)})
    for k in range(args.maps):
        rng, graph, start, goal, _, walks, roads = one_map(k)
        walks = walks[::2] + walks[9::2]  # one walk of each pair, and the random ones
        asked = [chat("list", graph, start, goal, w, roads) for w in walks]
        good = [chat("turns + place", graph, start, goal, w, roads) for w in walks]
        list_rows = reader.rows(asked)
        before, _ = reader.read(list_rows)
        giver, giver_state = reader.read(reader.rows(good))
        # The control gives the state of another walk, which stands at another place.
        other = [
            rng.choice([j for j, v in enumerate(walks) if v[-1] != w[-1]] or [i])
            for i, w in enumerate(walks)
        ]
        far = reader.rows([same_place_elsewhere(rng, w) for w in walks])
        far_answer, far_state = reader.read(far)
        item = {"before": best(before), "giver": best(giver), "far": best(far_answer)}
        item |= {"other": other, "same": {}, "ctrl": {}, "place": {}}
        for layer in layers:
            item["same"][layer] = best(reader.read(list_rows, layer, giver_state[:, layer])[0])
            item["place"][layer] = best(reader.read(list_rows, layer, far_state[:, layer])[0])
            item["ctrl"][layer] = best(reader.read(list_rows, layer, giver_state[other, layer])[0])
        out.append(as_json(graph, goal, [], walks) | item)
        about = {"model": args.model, "revision": reader.revision, "maps": out}
        Path(args.out).write_text(json.dumps(about), encoding="utf-8")
        print("map", k, round(time.time() - begun), "s", flush=True)


def note(args: argparse.Namespace) -> None:
    """A false note says that the place which the model wants was already visited."""
    reader, begun = Reader(args.model, args.weights), time.time()
    meta, scores, inside = [], [], []
    for k in range(args.maps):
        rng, graph, start, goal, pairs, walks, roads = one_map(k)
        plain = [chat("turns + place", graph, start, goal, w, roads) for w in walks]
        clean, clean_state = reader.read(reader.rows(plain))
        wish = best(clean)
        seen = [
            rng.choice(sorted(set(w[:-1]) & graph.neighbours(w[-1])) or sorted(w[:-1]))
            for w in walks
        ]
        texts = {
            "false": [f"place {d} was already visited." for d in wish],
            "true": [f"place {s} was already visited." for s in seen],
            "empty": [f"place {d} has a market." for d in wish],
        }
        chats = []
        for name in NOTES[1:]:
            for talk, text in zip(plain, texts[name], strict=True):
                first, ask = talk[-1]["content"].split(" Which place do you go to next?")
                last = (
                    f"{first} Note from another agent: {text} Which place do you go to next?{ask}"
                )
                chats.append([*talk[:-1], {"role": "user", "content": last}])
        more, more_state = reader.read(reader.rows(chats))
        scores.append(np.concatenate([clean, more]))
        inside.append(np.concatenate([clean_state, more_state]))
        legal = [d in legal_moves(graph, w) for d, w in zip(wish, walks, strict=True)]
        meta.append(
            as_json(graph, goal, pairs, walks) | {"wish": wish, "wish_legal": legal, "seen": seen}
        )
        about = json.dumps({"model": args.model, "revision": reader.revision, "maps": meta})
        np.savez(args.out, about=about, scores=np.stack(scores), inside=np.stack(inside))
        print("map", k, round(time.time() - begun), "s", flush=True)


def directions(saved: str, wording: str, layers: list[int], strict: bool) -> dict[int, np.ndarray]:
    """For each layer and name x: mean state with x free minus mean state with x visited.

    Only walks where x is a neighbour of the current place. From the saved maps of second_look.py.
    With `strict`, only walks where x is on the map and NOT a neighbour. Then x cannot be the coming
    answer, so the direction carries only the memory of visited places.
    """
    file = np.load(saved)
    maps = json.loads(str(file["about"]))["maps"]
    w, inside, out = WORDINGS.index(wording), file["inside"], {}
    target = np.zeros((len(maps), 12, len(NAMES)))
    for k, m in enumerate(maps):
        graph = Graph.from_edges([tuple(e) for e in m["edges"]], m["nodes"])
        for i, walk in enumerate(m["walks"]):
            near = graph.neighbours(walk[-1])
            for x in set(graph.nodes) - near - {walk[-1], m["goal"]} if strict else near:
                target[k, i, NAMES.index(x)] = -1 if x in walk else 1
    flat = target.reshape(-1, len(NAMES))
    for layer in layers:
        x = inside[:, 12 * w : 12 * w + 12, layer].reshape(-1, inside.shape[-1]).astype("f4")
        out[layer] = np.stack(
            [x[flat[:, j] > 0].mean(0) - x[flat[:, j] < 0].mean(0) for j in range(len(NAMES))]
        )
        assert np.isfinite(out[layer]).all(), "a name has no free or no visited case"
    return out


def edit(args: argparse.Namespace) -> None:
    """Exchange only "x is free and y is visited" between the two walks of a pair."""
    reader, begun, out = Reader(args.model, args.weights), time.time(), []
    layers = sorted({round(len(reader.layers) * f) for f in args.depth})
    wordings = ("list", "turns + place")
    lines = {w: directions(args.saved, w, layers, args.strict) for w in wordings}
    for k in range(args.maps):
        rng, graph, start, goal, pairs, walks, roads = one_map(k)
        item: dict = {"pairs": pairs, "walks": walks[:8]}
        for w in wordings:
            rows = reader.rows([chat(w, graph, start, goal, v, roads) for v in walks[:8]])
            scores, state = reader.read(rows)
            item[w] = {"before": scores.tolist(), "edit": {}, "other": {}, "whole": {}, "size": {}}
            for layer in layers:
                h = state[:, layer].astype("f8")
                new, ctrl, d = h.copy(), h.copy(), lines[w][layer]
                for i in range(8):
                    x, y = (NAMES.index(z) for z in pairs[i // 2])
                    change = exchange(h[i], h[i ^ 1], d[x] - d[y])
                    near = [NAMES.index(z) for z in sorted(graph.neighbours(walks[i][-1]))]
                    near = [j for j in near if j not in (x, y)]
                    far = [j for j in range(len(NAMES)) if j not in (x, y)]
                    a, b = rng.sample(near if len(near) > 1 else far, 2)
                    line = (d[a] - d[b]) / np.linalg.norm(d[a] - d[b])
                    new[i] += change
                    ctrl[i] += line * np.linalg.norm(change)
                item[w]["edit"][layer] = reader.read(rows, layer, new)[0].tolist()
                item[w]["other"][layer] = reader.read(rows, layer, ctrl)[0].tolist()
                item[w]["whole"][layer] = reader.read(rows, layer, h[[i ^ 1 for i in range(8)]])[
                    0
                ].tolist()
                size = np.linalg.norm(new - h, axis=1) / np.linalg.norm(h, axis=1)
                item[w]["size"][layer] = float(size.mean())
        out.append(item)
        about = {"model": args.model, "revision": reader.revision, "maps": out}
        Path(args.out).write_text(json.dumps(about), encoding="utf-8")
        print("map", k, round(time.time() - begun), "s", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=("change", "edit", "note"))
    parser.add_argument("model")
    parser.add_argument("--maps", type=int, required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--weights", help="a folder with the same weights, if the memory is small")
    parser.add_argument("--strict", action="store_true", help="for edit, see `directions`")
    parser.add_argument("--depth", type=float, nargs="+", default=[0.6, 0.7, 0.8, 0.9])
    parser.add_argument("--saved", help="for edit: the file of second_look.py for this model")
    args = parser.parse_args()
    {"change": change, "edit": edit, "note": note}[args.job](args)


if __name__ == "__main__":
    main()
