# Held, Not Used

[![ci](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml/badge.svg)](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml)

Other papers report that a language model can hold the right information inside and still act wrongly ([library](docs/research/1_held_or_used.md)). We ask: if the same walk is written in two ways, does a small model **hold which moves are legal in both, but follow the rule less in one**?

**The core paper, in one picture:** two walks end at the same place on the same map, but another move is legal. Does the model's choice change with the walk? We ask it once as "Your walk so far: A, B, C" and once as "A -> B -> C ->". Then we open the model and check if it knew the legal move both times.

## Where we are

**The main question is on hold since 1 January 2027.** In [a small first look at real models](docs/pre_pilot.md) the effect was mostly gone when we asked the models clearly. Steps 01, 02 (pairs only), 03 and 07 go on, because every version of the paper needs them.

- [**The work, in order**](TICKETS.md): 16 steps, who does what, and where the GPU comes in.
- [**The rules**](registration/CORE_PLAN.md): the core plan.
- **GPU:** 31 hours planned, never more than 59.8, from step 07. Steps 01 to 06 need only a laptop.
- The live state is in [`CONTEXT.md`](CONTEXT.md#state-of-the-work).

## Start here

| You have | Do this |
| --- | --- |
| 5 minutes | Read [`CONTEXT.md`](CONTEXT.md) |
| 12 minutes | Watch [the story video](media/held-not-used-explained.mp4). Download it if it does not play. It tells the older plan, where we compared early and late moves. The idea "held but not used" is the same, the main question is not |
| 30 minutes | Follow [`docs/ONBOARDING.md`](docs/ONBOARDING.md): set up and make your first change |
| 1 hour | Read [the learning pages](docs/learn/README.md): basics, the professor's paper, our plan, questions |
| An evening | Open [the research library](docs/research/README.md): about 200 papers with simple notes |

Already set up? See the idea in one minute:

```text
uv run hnu demo
```

## How to help without a GPU

| You are | Take |
| --- | --- |
| Teeyansh | [Step 01](TICKETS.md#step-01), then 02 |
| Jeffin | Review step 01, then [step 04](TICKETS.md#step-04). Until then read areas 1 and 3 of [the library](docs/research/README.md) |
| Hemu | [Step 03](TICKETS.md#step-03) |
| Somebody new | [Read one paper fully](https://github.com/hemu77/held-not-used/issues/39) and improve its card, or find one sentence in our docs which you did not understand and make it simple |

Write a comment on the issue before you start.

## What is where

| Path | What it has |
| --- | --- |
| [`docs/`](docs/README.md) | All documents, with one line for each |
| [`docs/CODE_TOUR.md`](docs/CODE_TOUR.md) | The code, file by file |
| `src/hnu/`, `tests/` | Maps, the swap maths, statistics, the lock for sealed maps, and a toy |
| `configs/registered.yaml` | Every registered number, in one place |
| [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md) | The rules of the core paper. `PLAN.md` next to it is the older, bigger plan |
| [`TICKETS.md`](TICKETS.md) | The 16 steps in order |
| [`docs/later/`](docs/later/README.md) | The warning test, the security test and other ideas for a later paper |
| [`ERRORS.md`](ERRORS.md) | Our mistakes, so that nobody repeats them |
| `paper/` | LaTeX and `refs.bib` |
| `.claude/agents/`, `.codex/agents/` | The AI helpers, with [`AGENTS.md`](AGENTS.md) as their rule book |

## Four rules we never break

1. No model sees the 900 sealed maps before the rules are frozen.
2. No number enters the paper without a run record.
3. A "no" or a "cannot tell" is reported at the same size as a "yes".
4. This repo is public, and ICML reviews are anonymous. So the paper never links to it, and nobody advertises the work as an ICML submission.
