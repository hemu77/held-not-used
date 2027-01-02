# Our plan, explained slowly

The exact rules are on one page: [`CORE_PLAN.md`](../../registration/CORE_PLAN.md). This page tells the same for a first reader. If the two differ, the plan wins.

Read [the basics](1_basics.md) first. Time: about 10 minutes.

## The one question

**When a small language model chooses a wrong next place on a map, which facts can we still read inside it?**

Think of a taxi driver who takes a wrong turn. There can be three reasons. He forgot where he has already been. He does not know where he is now. Or he knows both and still does not find the road. From outside we see which wrong turn it was, but not why. We look inside.

## The game

Roads: A-B, A-D, B-C, D-C, B-G, D-G. The goal is G. The rule: go to a neighbour which you have not visited.

| | Walk | Standing at | Legal next |
| --- | --- | --- | --- |
| Walk 1 | A, B, C | C | **D** |
| Walk 2 | A, D, C | C | **B** |

Same map, same place, one step of the history is different. This is a **pair**. (In the real maps the goal is never next door.)

We write the same walk in different ways. For example as a **list**: "Your walk so far: A, B, C". Or as **chat turns**: the model says one place in each turn, and we say "You are at B". The needed information is the same. In [our first looks](../first_looks.md) the models made many more wrong moves with the list.

## Experiment 1: read

We ask for the next place and count four kinds of wrong moves: back to a visited place, straight to the goal, a letter which is not on the map, and a place without a road.

Then a **probe**, a small detector, reads two facts from the numbers inside: where has the model been, and where is it now? We compare right and wrong moves.

**Be careful with one word.** If our probe cannot read a fact, the fact can still be there. So we write "not readable by our probe" and never "the model does not know it".

## Experiment 2: change

Reading a fact does not prove that the model uses it. So we change it. From walk 2 we take only "B is visited, D is free" or the other way round, and put it into walk 1. We change one direction among more than a thousand. Does the choice move?

One trap: "D is free" and "I will go to D" look almost the same inside when D is next door. So we learn the direction only from places which are **not** next door.

We compare with putting in **everything** from walk 2. If everything moves the choice by 0.60 and our small edit by 0.15, then the share is 0.25: what we changed is a quarter of what the whole state moves at this layer.

## Experiment 3: warn

Just before the model writes, can the inside tell us that the move will be wrong?

There are easy signs without looking inside: the model is not sure, or the place has many roads. The inside must be better than these signs, else it is not worth it.

## Experiment 4: mislead

We add one sentence: "Note from another agent: place D was already visited." It is false. Does the model give up its correct move? And inside: does it now read D as visited, or does it still read D as free and only obeys?

For a fair comparison we use a harmless sentence about the same place: "place D has a market."

## Three checks, and not more

1. **New maps.** We tune on practice maps. The numbers in the paper come from maps which nobody opened before.
2. **Something which should do nothing.** An edit for two other places. A harmless note.
3. **A simple rival.** Could we get the same without looking inside?

## When do we say yes?

Each experiment has one number. We say "the models do it" only if the number is clearly above zero in at least three of the four models, from both families. Else we say in which models. A "no" is shown at the same size.

## The numbers

| What | Number |
| --- | --- |
| Practice maps, sealed maps | 150 and 400 |
| Places in a map | 8 to 20, average degree 5 |
| Walks for each map | 12 |
| Models | Qwen3.5 2B and 4B, Gemma 4 E2B and E4B |
| GPU time | 25 hours planned, never more than 59.8 |

## What is not new

Others showed that models can know and not act, that wording matters, and that agents give in to other agents while they still hold the right fact ([Ni and Zou](../research/6_agent_security.md#ni2026silent)). What we did not find: one study which takes the wrong moves apart into their facts, on maps with an exact rule, and tests reading, changing, warning and misleading on the same walks. This is a statement about our searches, not a proof.

Next: [questions people ask](4_questions.md), then [the work in order](../../TICKETS.md).
