# Context

Read this first, whether you are a person or an AI assistant. The scientific rules are in [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md). The older [`PLAN.md`](registration/PLAN.md) is the big plan of 9 December. Where they differ, the core plan wins.

## The idea in one minute

A traveller has a map in the pocket. First few turns are right. Then he walks back into a town he already visited, with the map still in the pocket. We ask if language models do the same.

The model gets a graph and one rule: from each place, move to a neighbour you have not visited yet, until you reach the goal. Moves which follow the rule are **legal**.

- Example map: roads A-B, A-D, B-C, D-C, B-G, D-G.
- Walk A, B, C: the legal next move is D.
- Walk A, D, C: the legal next move is B.
- Same map, same place, same number of steps. Only the history differs. This pair is the heart of the paper.

## Words

| Word | Meaning here |
| --- | --- |
| Probe | A small detector trained to read an answer from the model's hidden activity |
| Held | A probe can tell the legal place from the blocked one, on maps it has never seen |
| Used | When we replace that part with the part from the matched walk, the choice moves the matching way |
| Swap | Replace only the named part of the activity, leave the rest |
| Choice k | The k-th move after the start. Early is 3 and 4, late is 5 and 6 |
| Lag | How many steps ago the blocked place was visited |
| Sealed | Nobody, and no model, has opened it |
| Freeze | The day when all rules are locked |
| H1 | The passing rule of the core paper |
| Pair ranking | How often the probe puts the legal place above the blocked one. 0.5 is guessing |
| Recurrence | A running memory which some models have besides attention |

## What we want to claim, if the test passes, and what not

Nothing is shown yet. If H1 passes, we claim one thing: on the same maps, with memories of the same age, small models respond less to a change in what is legal at later choices, while legality can still be read inside.

We do **not** claim that "held but not used" is a new idea, that length or time is the reason, that this causes the mistakes in free walks, or that it holds for large models or other languages.

## People

| Person | Role |
| --- | --- |
| Hemu (`hemu77`) | Lead. Hook engine, every GPU run, freeze, submission |
| Teeyansh | Maps, pairs, probes, the judge, results |
| Jeffin | Swap score, tool checks, wrong-map check, second judge, limits and ethics |

When we have GPU access, only Hemu has it (see the state below). Everybody else writes code which runs on a CPU with a toy or a tiny model.

## State of the work

Update this block when a step is finished.

- **30 December 2026: ready to start.** The core plan, the 16 steps, the checks and the toy are ready. Two outside-style reviews were taken in.
- **Start now:** [step 01](TICKETS.md#step-01) and [step 03](TICKETS.md#step-03). They need no GPU.
- **Waiting:** a GPU, for [step 07](TICKETS.md#step-07). Last safe day 9 January.
- No language model has been run. There are no results.

## Numbers which people keep asking

- Maps: 150 for practice, 900 sealed, 400 or more used. 8 to 20 places, about 5 roads per place.
- Four models: Qwen3.5 2B and 4B, Gemma 4 E2B and E4B.
- GPU: never more than 59.8 hours. 31 are planned, 28.8 are in reserve.
- H1 passes if at least 3 of the 4 models pass, at an error level of 5%.
- ICML: abstract 14 January, paper 22 January, fee of $20 by 28 January.
