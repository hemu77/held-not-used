# Held, Not Used

[![ci](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml/badge.svg)](https://github.com/hemu77/held-not-used/actions/workflows/ci.yml)

Other papers report that a language model can hold the right information inside and still act wrongly ([library](docs/research/1_held_or_used.md)). We ask: as a walk gets longer, does a small model **still hold which moves are legal, but use that less**?

One paper, three tests:

| Test | Question | Owner |
| --- | --- | --- |
| 1. Swap | If we change "what is legal" inside the model, does its choice follow, early and late in a walk? | Teeyansh |
| 2. Warning | Can we see the first mistake coming, one full move before? | Teeyansh |
| 3. Security | Can a look inside help to catch a permitted action which rests on a planted lie? | Jeffin |

Hemu leads, does the model surgery and runs the GPU jobs.

## Where we are

**Plan ready. No language model has been run yet.** Nothing in this repo is a result.

**GPU work is on hold since 30 December 2026**, because GPU access is not clear. The dates in the tickets are old and will be set again. Reading, code, tests and writing can go on without a GPU. The live state is always in [`CONTEXT.md`](CONTEXT.md#state-of-the-work).

## Start here

| You have | Do this |
| --- | --- |
| 5 minutes | Read [`CONTEXT.md`](CONTEXT.md) |
| 12 minutes | Watch [the story video](media/held-not-used-explained.mp4). Download it if it does not play. It has older dates, and it says "probe correlation" where it should say "map similarity" |
| 30 minutes | Follow [`docs/ONBOARDING.md`](docs/ONBOARDING.md): set up and make your first change |
| 1 hour | Read [the learning pages](docs/learn/README.md): basics, the professor's paper, our plan, questions |
| An evening | Open [the research library](docs/research/README.md): about 190 papers with simple notes |

Already set up? See the idea in one minute:

```text
uv run hnu demo
```

## How to help without a GPU

| You like | Good first work |
| --- | --- |
| Reading | Take one paper from [the library](docs/research/README.md), read it fully, and improve its card. For most cards we have read only a part |
| Statistics | Simulate walks where only map difficulty matters, and check how much a pooled AUROC fools us ([Q5](docs/research/open_questions.md#q5-is-there-any-warning-left-after-difficulty-is-removed)) |
| Coding | Write the map generator and its tests (ticket [T-01](TICKETS.md#t-01)). It is pure Python. Teeyansh owns it, so ask him first |
| Security | Write the threat model: who attacks, what he can touch, what counts as success, with three examples (ticket [J-01](TICKETS.md#j-01), Jeffin). It needs no GPU |
| Writing | Find one sentence in our docs which you did not understand, and make it simple |
| Breaking things | Find an input which breaks `src/hnu`. Add it as a test |

If the row has a ticket, write a comment on its issue. If not, open a "Piece of work" issue with one sentence. Then two people do not do the same work.

## What is where

| Path | What it has |
| --- | --- |
| [`docs/`](docs/README.md) | All documents, with one line for each |
| [`docs/CODE_TOUR.md`](docs/CODE_TOUR.md) | The code, file by file |
| `src/hnu/`, `tests/` | Maps, the swap maths, statistics, the lock for sealed maps, and a toy |
| `configs/registered.yaml` | Every registered number, in one place |
| [`registration/PLAN.md`](registration/PLAN.md) | The full agreed plan |
| [`TICKETS.md`](TICKETS.md) | All 35 tickets. They will be redesigned |
| [`ERRORS.md`](ERRORS.md) | Our mistakes, so that nobody repeats them |
| `paper/` | LaTeX and `refs.bib` |
| `.claude/agents/`, `.codex/agents/` | The AI helpers, with [`AGENTS.md`](AGENTS.md) as their rule book |

## Four rules we never break

1. No model sees the 900 sealed maps before the rules are frozen.
2. No number enters the paper without a run record.
3. A "no" or a "cannot tell" is reported at the same size as a "yes".
4. This repo is public, and ICML reviews are anonymous. So the paper never links to it, and nobody advertises the work as an ICML submission.
