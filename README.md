# Held, Not Used

[![ci](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml/badge.svg)](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml)

A small language model walks on a map. Sometimes it goes back to a place which it already visited, or takes a road which does not exist. We ask: **when it chooses a wrong place, which facts can we still read inside it?**

We test it in four ways on the same walks: **read** the facts, **change** one of them, **warn** before the wrong move, and **mislead** the model with one false sentence.

## Where we are

**Good to start.** The plan is [one page](registration/CORE_PLAN.md), the work is [8 steps](TICKETS.md). In [small first looks at real models](docs/first_looks.md) every experiment was tried one time. They are not results of the paper.

- **GPU:** 25 hours planned, never more than 59.8, from step 5. Steps 1 to 4 need only a laptop.
- **Still open:** the professor's yes to the new question, before step 6.
- The live state is in [`CONTEXT.md`](CONTEXT.md#state-of-the-work).

## Start here

| You have | Do this |
| --- | --- |
| 5 minutes | Read [`CONTEXT.md`](CONTEXT.md) |
| 12 minutes | Watch [the story video](media/held-not-used-explained.mp4). Download it if it does not play. It tells the older plan. The maps, the probe and the swap are the same, the main question is not |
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
| Teeyansh | [Step 1](TICKETS.md#step-01), then 3 |
| Jeffin | Review step 1, then [step 4](TICKETS.md#step-04). Until then read the five papers which it names |
| Hemu | [Step 2](TICKETS.md#step-02) |
| Somebody new | [Read one paper fully](https://github.com/hemu77/held-not-used/issues/39) and improve its card, or find one sentence in our docs which you did not understand and make it simple |

Write a comment on the issue before you start.

## What is where

| Path | What it has |
| --- | --- |
| [`docs/`](docs/README.md) | All documents, with one line for each |
| [`docs/CODE_TOUR.md`](docs/CODE_TOUR.md) | The code, file by file |
| `src/hnu/`, `tests/` | Maps, the swap maths, statistics, the lock for sealed maps, and a toy |
| `configs/registered.yaml` | Every registered number, in one place |
| [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md) | The plan, one page. Older and bigger plans are next to it |
| [`TICKETS.md`](TICKETS.md) | The 8 steps in order |
| [`docs/later/`](docs/later/README.md) | Ideas which are not in this paper |
| [`ERRORS.md`](ERRORS.md) | Our mistakes, so that nobody repeats them |
| `paper/` | LaTeX and `refs.bib` |
| `.claude/agents/`, `.codex/agents/` | The AI helpers, with [`AGENTS.md`](AGENTS.md) as their rule book |

## Four rules we never break

1. No model sees the 400 sealed maps before the rules are frozen.
2. No number enters the paper without a run record.
3. A "no" or a "cannot tell" is reported at the same size as a "yes".
4. This repo is public, and ICML reviews are anonymous. So the paper never links to it, and nobody advertises the work as an ICML submission.
