# Context

Read this first, whether you are a person or an AI assistant. If this file and `registration/PLAN.md` differ on dates or roles, this file is newer. On scientific rules the plan wins, unless `docs/DECISIONS.md` has an accepted change.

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
| Held | A probe can read which moves are legal, on graphs it has never seen |
| Used | When we replace that part with the part from the matched walk, the choice moves the matching way |
| Swap | Replace only the named part of the activity, leave the rest |
| Choice k | The k-th move after the start. Early is 3 and 4, late is 5 and 6 |
| Lag | How many steps ago the blocked place was visited |
| Sealed | Nobody, and no model, has opened it |
| Guard | A check just before an action. It says allow or block |
| Freeze | The day when all rules are locked |
| H1, H2, H3 | The passing rules of Tests 1, 2 and 3 |
| AUROC | How well a warning score ranks bad cases above good ones. 0.5 is a coin, 1 is perfect |
| Recurrence | A running memory which some models have besides attention |
| Diversion | A permitted action which only the planted lie explains, while the clean twin did the job properly |

## What we want to claim, if the tests pass, and what not

Nothing is shown yet. If the tests pass, we claim the **combination**: (1) a swap response tracked along a walk, with the wrong-map account tested on the same graphs, (2) that measurement on Olmo 3 and Olmo Hybrid, (3) a warning that adds to a strong failure predictor and is tested once on Granite, (4) the added protection of a legality reading for permitted actions which rest on a false fact.

We do **not** claim that "held but not used" is a new idea, that recurrence causes any difference, that our guard makes agents safe, or that the result holds for large models or other languages.

## People

| Person | Role |
| --- | --- |
| Hemu (`hemu77`) | Lead. Model surgery, every GPU run, final decisions, submission |
| Teeyansh | Maps, probes, statistics, Tests 1 and 2 |
| Jeffin | Security, Test 3 |

When we have GPU access, only Hemu has it (see the state below). Teammates write code that runs on CPU with tiny or fake models. Hemu runs it on the cluster.

## State of the work

Update this block when a checkpoint passes.

- **30 December 2026: GPU work is on hold.** Hemu may have lost GPU access for some time. The team dates in the calendar and in the tickets were written before this, and the tickets will be redesigned. ICML's own dates did not change.
- Done: plan agreed, repo, starter code with tests, a toy which shows the idea, learning pages, research library.
- Not done: no language model has been run. Timing, registration and all three tests are open.
- Everything which needs only a CPU can go on. See the [README](README.md#how-to-help-without-a-gpu).

## Numbers which people keep asking

- 150 practice maps, 900 sealed, up to 400 used. Maps have 7 to 20 places.
- 246 GPU-hours, or 319.8 with a 30% reserve. $0 on university clusters inside the allocation. Rented: $551.94, or $717.52 with the reserve.
- H1 passes if at least 3 of 4 main models pass. H2 needs an AUROC gain of 0.05. H3 must beat every other helper guard, on both models.
- 408 harmless tasks with zero wrong blocks certify "at most 1%" at our level.
- Chance of any false main claim: at most 5%.
