# Context

Read this first, whether you are a person or an AI assistant. The rules are on one page: [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md). Everything in `registration/old/`, `registration/old/PLAN.md` and `docs/later/` is older. Where they differ, the one page wins.

## The idea in one minute

A taxi driver takes a wrong turn. Did he forget where he has been, does he not know where he is, or does he know both and still not find the road? From outside we see the wrong turn, but not why. We look inside small language models.

The model gets a map and one rule: from each place, move to a neighbour which you have not visited yet, until you reach the goal. Moves which follow the rule are **legal**.

- Example map: roads A-B, A-D, B-C, D-C, B-G, D-G.
- Walk A, B, C: the legal next move is D. Walk A, D, C: the legal next move is B.
- Same map, same place, one step of the history is different. This is a **pair**.
- The same walk can be written as a list or as chat turns. The information is the same, and the models do much better with chat turns.

## Words

| Word | Meaning here |
| --- | --- |
| Probe | A small detector trained to read an answer from the model's hidden activity |
| Readable | A probe can tell the fact on maps which it has never seen. "Not readable" means only: not by our probe |
| Used | When we change the fact inside, the choice changes with it |
| Swap | Replace only the named part of the activity, leave the rest |
| Choice k | The k-th move after the start. We use 3, 4, 5 and 6 |
| Lag | How many steps ago the blocked place was visited |
| Sealed | Nobody, and no model, has opened it |
| Freeze | The day when all rules are locked |
| Recurrence | A running memory which some models have besides attention |

## What we do not claim

That we are the first to see that models know and do not act, that wording matters, or that agents mislead each other. Others showed all three. That it holds for large models or real tasks.

## People

| Person | Role |
| --- | --- |
| Hemu (`hemu77`) | Lead. The reader, every GPU run, the lock, submission |
| Teeyansh | Maps and walks, probes, experiments 1 and 2, figures |
| Jeffin | Experiments 3 and 4 (warning and false notes), related work, limits and ethics |

When we have GPU access, only Hemu has it (see the state below). Everybody else writes code which runs on a CPU with a toy or a tiny model.

## State of the work

Update this block when a step is finished.

- **2 January 2027: good to start.** One page of plan, 8 steps. Every experiment was tried one time on a real model ([first looks](docs/first_looks.md)), and two Fable reviewers attacked the plan. Their points are in.
- **Start now:** [step 1](TICKETS.md#step-01) and [step 2](TICKETS.md#step-02). They need no GPU.
- **Waiting:** the professor's yes to the new question (before step 6), and a GPU (for step 5, last safe day 10 January).
- There are no results for the paper yet.

## Numbers which people keep asking

- Maps: 150 for practice, 400 sealed. 8 to 20 places, average degree 5. 12 walks for each map.
- Four models: Qwen3.5 2B and 4B, Gemma 4 E2B and E4B.
- GPU: never more than 59.8 hours. 25 are planned.
- We say "the models do it" only if the interval is above zero in at least 3 of 4 models, from both families.
- ICML: abstract 14 January, paper 22 January, fee of $20 by 28 January. ICML is the first choice. If the paper is not complete on 21 January, it goes to the next venue.
