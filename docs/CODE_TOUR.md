# The code, in one walk

The code is small. You can read all of it in one evening. Start `uv run python` and try the lines as you read.

```mermaid
flowchart LR
  G["graphs.py<br>maps, legal moves, pairs"] --> S["swap.py<br>the swap and q"]
  G --> T["toy.py<br>a pretend model"]
  S --> T
  T --> C["cli.py<br>demo, doctor, check"]
  S --> R["results<br>not written yet"]
  ST["stats.py<br>bounds, Holm"] --> R
  RE["registration.py<br>the lock"] --> R
  RL["runlog.py<br>what ran, when"] --> R
```

| File | What it does | Test |
| --- | --- | --- |
| `src/hnu/graphs.py` | Makes maps, says which moves are legal, finds matched walks | `tests/test_graphs.py` |
| `src/hnu/swap.py` | The maths of the swap, the score q, and the warning score | `tests/test_swap.py` |
| `src/hnu/toy.py` | A pretend walker. You choose how well it holds the rules and how much it uses them | `tests/test_toy.py` |
| `src/hnu/stats.py` | Exact bounds and the Holm rule | `tests/test_stats.py` |
| `src/hnu/registration.py` | Refuses to open sealed maps before the rules are frozen | `tests/test_registration.py` |
| `src/hnu/runlog.py` | Writes a record for each run, and refuses to start from code which is not committed | `tests/test_runlog.py` |
| `src/hnu/cli.py` | `hnu demo`, `hnu doctor`, `hnu check` | `tests/test_cli.py` |
| `configs/registered.yaml` | All registered numbers, one time | |
| `scripts/` | Checks for GitHub, the library builder, the agent sync | `tests/test_checks.py`, `tests/test_library.py` |

## Try it

```python
from hnu.cli import example_map
from hnu.graphs import legal_moves, matched_pairs

graph = example_map()
print(legal_moves(graph, ("A", "B", "C")))  # prints frozenset({'D'}), so D
print(len(matched_pairs(graph, "A", 3, goal="G")))  # 1 pair at choice 3: only C has another choice
```

## What is not there yet

The only code which runs a real language model is `scripts/pre_pilot.py`, a small first look which changes nothing inside the model. The real tool starts with step 03. When it comes, it must give the same answers as the maths in `swap.py` on the toy. That is why the toy exists: we know the truth inside it, so a wrong tool is caught before it touches a real model.

## Four rules in this code

1. A formula lives in one place. Import it, do not write it again.
2. A registered number comes from `configs/registered.yaml`.
3. We split by map, never by prompt.
4. Failed and missing cases are counted, never dropped silently.
