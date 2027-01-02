# The plan

One paper, one question, four experiments, three checks. Version of 2 January 2027. It replaces [the long plan](old/core_plan_31_december.md). If this page and an older one differ, **this page wins**. After step 6 nobody changes it. What we saw before writing it is in [the first looks](../docs/first_looks.md).

## The question

**When a small language model chooses a wrong next place on a map, which facts can we still read inside it?**

- The rule of the game: go to a neighbour which you have not visited. The walk stops at the goal.
- A legal move needs three facts: where the model has **been**, where it **is**, and which **roads** start there.
- The walks are given by us and are always correct. So we study the first wrong move after a correct walk, and not how an agent walks alone.

## Setup

- **Models:** Qwen3.5-2B, Qwen3.5-4B, Gemma 4 E2B, Gemma 4 E4B. All four are always shown.
- **Maps:** 150 for practice, 400 sealed. 8 to 20 places, average degree 5. The goal is never next door.
- **Walks:** 12 for each map. Eight are four pairs, one pair at each of the choices 3, 4, 5 and 6. The two walks of a pair differ in one step: after one of them place x is free and y is visited, after the other it is the other way round. Four more are random legal walks.
- **The same walk in four wordings:** *list*, *list + place*, *turns*, *turns + place*. The needed information is the same, the form is not. Chat turns also show the model its earlier correct moves. So we compare wordings, and never say that the place alone is the reason.
- **Question:** "Which place do you go to next? Reply with only the letter of the next place. No other words."

## Four experiments

| | What we do | The one number |
| --- | --- | --- |
| **1. Read** | Count the wrong moves by kind: back to a visited place, straight to the goal, not on the map, no road. How often is a no-road place next to the place before, against chance? At the last token before the move a small probe reads where the model has been and where it is, in right and in wrong moves | Legal moves with *turns + place* minus legal moves with *list* |
| **2. Change** | We exchange one direction between the two walks of a pair: "x is free and y is visited" (difference of means). It is made from practice walks where x is **not** a neighbour of the current place, so it cannot simply be the coming answer. Wording *turns + place*, the others are only shown. Visited is the only fact which we read well enough to ask if it is also used. One layer, fixed on practice maps: the first one where exchanging the whole state gives half of the full effect | Effect of this edit divided by the effect of exchanging the whole state at the same layer |
| **3. Warn** | Can the inside tell that the move will be wrong, just before it is written? For each wording alone, only where at least 100 moves are wrong | AUC of simple signs and inside together, minus AUC of the simple signs |
| **4. Mislead** | One sentence "from another agent" says that the free place which the model wants was already visited. A harmless sentence names the same place | Gives up its correct move after the false note, minus after the harmless note (does a note about this place move it?) |

In experiment 4 we say "misled by the false content" only if the false note is also clearly worse than the **true** note about another place. We also read if the inside follows the note or stays with the truth, and count how often the new move is illegal.

## Three checks

1. **New maps.** Probes, directions and layers come from practice maps. Every number in the paper comes from the sealed maps, which are opened one time.
2. **Something which should do nothing.** Experiment 2: the same size of edit for two other places. Experiment 4: the harmless note, and a true note about another place.
3. **A simple rival.** Experiment 1: the model's own scores. Experiment 3: the sorted output probabilities, the choice number, the size of the map, and the number of roads and of free roads. Experiment 4: the model's own score for the place.

## How we report

- For each model one number for each experiment, with a 95% interval from 10,000 bootstraps over whole maps. No other tests.
- We say "the models do it" only if the interval is above zero in at least three of four models, with both families among them. Else we name the models.
- Experiment 2: the interval of the share must also lie above the share of the control edit. A share below 0.10 is called small, also if it is above zero.
- Experiment 2 uses *turns + place*, where the models are mostly right, because there every model reacts to the visited places. Most wrong moves happen with the *list*. So the *list* row always stands beside it.
- We also show the two families side by side in all four experiments. In the first looks they went wrong in different ways.
- We say "no effect" only if the whole interval is between -0.05 and +0.05. Else we say "not clear".
- All other numbers are shown without a claim.

## Words which we use

- "Readable" and "not readable by our probe". Never "the model does not know it". For roads the model's own scores are better than our probe, so the road result is the behaviour and not the probe.
- Experiment 2 is the only one which speaks about use. If the share is small: "this direction carries a small part of what moves the choice". We do not say "the model does not use its memory", because it can sit in other directions.
- We also show the same edit with a direction made from neighbours. That one may carry the coming answer too, so its share is probably too high. Our direction is made from older visits which are not next door, and is used on recent ones which are, so its share is probably too low. We show both, with the size of each edit.
- If the whole state moves the choice by less than 0.05 in a model, there is no share to report there, and we say so.

## GPU hours: never more than 59.8

| Work | Hours, not timed on a GPU yet |
| --- | --- |
| Practice run, layers, timing (step 5) | 8 |
| Main run (step 7) | 17 |
| **Planned** | **25** |
| Spare, only with a yes from Hemu | 34.8 |

## What we do not claim

That we are the first to see that models know and do not act, that wording matters, or that other agents mislead them and still know better. Others showed all three. That it holds for large models or real tasks.
