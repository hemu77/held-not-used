# Context

Read this first, whether you are a person or an AI assistant. The scientific rules are in [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md). The older [`PLAN.md`](registration/PLAN.md) is the big plan of 9 December. Where they differ, the core plan wins.

## The idea in one minute

A traveller has the right map in the pocket. Ask him one way, and he looks at it and goes the right way. Ask him in another way, and he walks back into a town he already visited, with the map still in the pocket. We ask if language models do the same.

The model gets a graph and one rule: from each place, move to a neighbour you have not visited yet, until you reach the goal. Moves which follow the rule are **legal**.

- Example map: roads A-B, A-D, B-C, D-C, B-G, D-G.
- Walk A, B, C: the legal next move is D.
- Walk A, D, C: the legal next move is B.
- Same map, same place, same number of steps. Only one step of the history differs.
- The same walk can be written as "Your walk so far: A, B, C" or as "A -> B -> C ->". **Same walk, two wordings: this is the heart of the paper.**

## Words

| Word | Meaning here |
| --- | --- |
| Probe | A small detector trained to read an answer from the model's hidden activity |
| Held | A probe can tell the legal place from the blocked one, on maps it has never seen |
| Probe ranking, choice ranking | How often is the legal place put above the blocked one: by the probe, and by the model's own scores. 1 is perfect, 0.5 is guessing |
| Followed | The model's own choice changes with what is legal. Measured by choice ranking |
| Strong, weak | The wording where a model follows the rule most, and least. Chosen on practice maps |
| Fall | Number in the strong wording minus number in the weak one |
| Swap | Replace only the named part of the activity, leave the rest |
| Choice k | The k-th move after the start. Early is 3 and 4, late is 5 and 6 |
| Lag | How many steps ago the blocked place was visited |
| Sealed | Nobody, and no model, has opened it |
| Freeze | The day when all rules are locked |
| H1 | The main claim: in the weak wording the choice falls much more than the reading |
| H2 | The reason: the same edit of legality moves the choice less in the weak wording. Only if H1 passes |
| Recurrence | A running memory which some models have besides attention |

## What we want to claim, if the test passes, and what not

Nothing is shown yet. If H1 passes, we claim one thing: for the same walks on the same maps, small models follow the rule less in one wording than in another, while legality can still be read inside.

We do **not** claim that "held but not used" is a new idea, that we discovered prompt sensitivity, that one wording is best for all models, or that it holds for large models or other languages.

## People

| Person | Role |
| --- | --- |
| Hemu (`hemu77`) | Lead. Hook engine, every GPU run, freeze, submission |
| Teeyansh | Maps, pairs, probes, the judge, results |
| Jeffin | Swap score, tool checks, wrong-map check, second judge, limits and ethics |

When we have GPU access, only Hemu has it (see the state below). Everybody else writes code which runs on a CPU with a toy or a tiny model.

## State of the work

Update this block when a step is finished.

- **1 January 2027: the main question is ON HOLD.** With a clearly asked question the models mostly follow the rule, so the new main test would probably fail. Steps 01, 02 (pairs only), 03 and 07 go on. See [the first look](docs/pre_pilot.md).
- **31 December 2026: new main question.** Four review agents checked the plan, and [a small first look](docs/pre_pilot.md) at three of the four models went against the old one (early against late). Now we compare two wordings (D-035 to D-039).
- **30 December 2026: ready to start.** The core plan, the 16 steps, the checks and the toy are ready.
- **Start now:** [step 01](TICKETS.md#step-01) and [step 03](TICKETS.md#step-03). They need no GPU.
- **Waiting:** a GPU, for [step 07](TICKETS.md#step-07). Last safe day 9 January.
- No GPU was used. There are no results for the paper.

## Numbers which people keep asking

- Maps: 150 for practice, 900 sealed, 400 used. 8 to 20 places, average degree 5.
- Four models: Qwen3.5 2B and 4B, Gemma 4 E2B and E4B.
- GPU: never more than 59.8 hours. 31 are planned, 28.8 are in reserve.
- H1 passes if at least 3 of the 4 models pass, at an error level of 5%.
- ICML: abstract 14 January, paper 22 January, fee of $20 by 28 January.
