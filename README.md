# Held, Not Used

Language models can hold the right map inside and still make a wrong move. We test whether, as a walk gets longer, a model **still holds which moves are legal but acts on that less**.

One paper, three tests:

| Test | Question | Owner |
| --- | --- | --- |
| 1. Swap | If we change the legality inside the model, does its choice follow, early and late in a walk? | Teeyansh |
| 2. Warning | Can we see the first mistake coming, one full move ahead? | Teeyansh |
| 3. Defence | Does reading the inside help a guard catch a permitted action that rests on a planted lie? | Jeffin |

Hemu leads, does the model surgery and runs every GPU job.

**Status on 26 December 2026: planning is complete, no experiment has been run.** Nothing in this repo is a result yet.

## Start here

1. Watch the 12-minute story: [`media/held-not-used-explained.mp4`](media/held-not-used-explained.mp4) (download it if the page does not play it). It shows the plan's older freeze date of 21 December. The live dates are in the calendar below.
2. Read [`CONTEXT.md`](CONTEXT.md) (5 minutes), then [`docs/CALENDAR.md`](docs/CALENDAR.md).
3. Open [`TICKETS.md`](TICKETS.md). All 35 tickets are in this one file. The GPU pilot comes first.
4. Before every work session, read [`ERRORS.md`](ERRORS.md).

## Set up (5 minutes, no GPU needed)

```bash
git clone https://github.com/hemu77/held-not-used && cd held-not-used
# install uv first: https://docs.astral.sh/uv/
uv sync
uv run pre-commit install
uv run pytest
```

All tests should pass. They reproduce the plan's own numbers, for example that choice 3 is the earliest possible swap (0, 0 and 12 pairs) and that the harmless audit needs 408 tasks.

## What is where

| Path | What it has |
| --- | --- |
| `src/hnu/graphs.py` | Maps, legal moves, matched walk pairs |
| `src/hnu/swap.py` | Reference maths for the swap and the warning score |
| `src/hnu/stats.py` | Exact bounds and Holm |
| `src/hnu/registration.py` | The lock: sealed maps do not open before the rules are frozen |
| `src/hnu/runlog.py` | A manifest for every run |
| `configs/registered.yaml` | Every registered number, in one place |
| `registration/PLAN.md` | The full agreed plan (9 December version) |
| `docs/papers.md` | All 54 papers with links, and the ones nearest to our claims |
| `paper/` | LaTeX and `refs.bib` |
| `slurm/`, `runs/` | GPU job template and the run list |

## Three rules we never break

1. No model sees the 900 sealed maps before the freeze.
2. No number enters the paper without a run manifest.
3. A "no" or "cannot tell" result is reported at the same size as a "yes".

This repo is **private**. ICML reviews are anonymous, so please do not make it public or share it before the decision.
