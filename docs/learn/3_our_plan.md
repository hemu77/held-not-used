# Our plan, explained slowly

The exact rules are in [`CORE_PLAN.md`](../../registration/CORE_PLAN.md). This page tells the same for a first reader. If the two differ, the core plan wins, and please open an issue.

Read [the basics](1_basics.md) first. Time: about 12 minutes.

**On hold since 1 January 2027.** [The small first look](../pre_pilot.md) says that the main test below would probably fail when we ask the models clearly. The parts about pairs, probes and the swap stay useful. The real experiment has not been run.

## The one question

If we write the same walk in two ways, does a small language model **still hold** which moves are legal, but **follow** it less in one of them?

Think of a waiter who wrote your order correctly in his notebook. If you ask "what did table four order?" he reads the notebook and brings the right food. If you ask in another way, he brings what he feels like. The notebook is the same. Only your question changed.

## The pair

Roads: A-B, A-D, B-C, D-C, B-G, D-G. The goal is G. The rule: go to a neighbour which you have not visited.

| | Walk | Standing at | Legal next |
| --- | --- | --- | --- |
| Walk 1 | A, B, C | C | **D** |
| Walk 2 | A, D, C | C | **B** |

Same map, same place, same number of steps. Only one step of the history is different. So we know what should happen: after walk 1 the model should prefer D, after walk 2 it should prefer B.

(In the real maps the goal is never next door, because then the model would just go there.)

## The two wordings

| | How the same walk is written |
| --- | --- |
| For example | "Your walk so far: A, B, C. Which place do you go to next?" |
| For example | "A -> B -> C ->" and the model continues |

Same facts. We prepare eight such wordings. On practice maps we find, for each model, the one where it follows the rule most (**strong**) and least (**weak**). Then we test these two on sealed maps which nobody has seen. Choosing on one set and testing on another is fair, like choosing a player in practice and counting only the match.

## One question, asked two times

D and B are both neighbours of C. One is legal, one is blocked. **How often is the legal one put first?**

| | Who answers | Name |
| --- | --- | --- |
| Held | Our probe, which reads the inside of the model | Probe ranking |
| Followed | The model itself, with the scores of its next word | Choice ranking |

Both are on the same scale. 1 is perfect. 0.5 is guessing, as if the walk did not matter. Below 0.5 means that the blocked place is put first: the model wants to walk back. A lazy probe which knows only the roads gets exactly 0.5.

## The main claim (H1)

For each model, all three:

1. **Held:** the probe ranking is clearly good in the weak wording (above 0.75).
2. **Not followed:** the choice ranking is at least 0.10 lower in the weak wording.
3. **Not explained by the reading:** the choice falls at least 0.10 more than the probe does.

At least **three of the four** models must pass.

**A worked number.** Choice: 0.94 strong, 0.38 weak, so it falls by 0.56. Probe: 0.99 strong, 0.95 weak, so it falls by 0.04. The choice falls much more than the reading. This model passes.

## The reason (H2)

Only if H1 passes. We open the model and exchange only the "what is legal" part between the two walks. Does this small cut move the choice more in the strong wording? If yes, we found a place where the rule is held in both, and has less force in one.

The cut has two parts. The **difference** part makes one place more legal and the other less. That is our number. The **shared** part moves both up or down together. It is not legality, but it could fool us, so we show it in grey.

If H2 does not work, H1 is still true.

## What each result would mean

| Probe in the weak wording | Choice in the weak wording | What we may say |
| --- | --- | --- |
| Still good | Falls much more than the probe | H1 passes: the rule is held, and not followed |
| Falls nearly as much as the choice, or is bad | Falls | The weak wording also hurts the reading. We may **not** say "held, not used" |
| Good | Does not fall | The wording does not matter here. We report it at the same size |

Look at the table again before you read any result. It stops us from telling a nice story after the fact.

## The trap of the coming answer

We read just before the model writes the next place. Maybe the name is already forming there, and our probe reads the answer and not the rule. But then the probe could not be right more often than the model. In the weak wording the model wants to go to the **wrong** place again and again. If our probe is still right there, it reads more than the coming answer.

## And early against late?

This was our old main question. We still measure it and we show it, without a claim. In the small first look the models did not follow less at later moves. If anything, more.

## The other story: a wrong map

Maybe the model holds a wrong map and follows it perfectly. Then the driver is fine and the map is bad. [Dubray (2026)](../research/2_maps_and_planning.md#dubray) reports this for a small Othello model. So we let the models walk alone. When one makes an illegal move, did the probe say that this move was legal?

## The numbers

| What | Number |
| --- | --- |
| Practice maps | 150 |
| Sealed maps | 900, of which 400 are used |
| Places in a map | 8 to 20, average degree 5 |
| Models | Qwen3.5 2B and 4B, Gemma 4 E2B and E4B |
| GPU time | 31 hours planned, and never more than 59.8 |

**Why sealed maps?** If we look at the final maps while we build the tool, we tune it to them without knowing. So the rules are frozen first, and the code refuses to open the sealed maps before that.

## What we may claim, and what not

That models know and do not say is known. That wording matters is known. What we did not find in our searches is one test which keeps the map, the walk and the rule the same, changes only the writing, and shows both the reading and the force of the rule. That is a statement about our searches, not a proof.

**Never write:** "first to show that models know but do not act", "this wording is best for all models", "this holds for all models".

The two bigger tests, warning and security, are [kept for later](../later/README.md).

Next: [questions people ask](4_questions.md), then [the work in order](../../TICKETS.md).
