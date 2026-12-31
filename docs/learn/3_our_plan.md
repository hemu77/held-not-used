# Our plan, explained slowly

The exact rules are in [`CORE_PLAN.md`](../../registration/CORE_PLAN.md). This page tells the same for a first reader. If the two differ, the core plan wins, and please open an issue.

Read [the basics](1_basics.md) first. Time: about 15 minutes.

**No experiment has been run yet.** Everything here is what we will do, not what we found.

## The one question

At later choices, does a small language model **still hold** which moves are legal, but **use** it less?

Think of a waiter who wrote your order correctly. In the first few minutes he checks his notes. Later he brings what he feels like. The notes are still correct in his pocket.

## The pair

Roads: A-B, A-D, B-C, D-C, B-G, D-G. The goal is G, and a walk stops there. The rule: go to a neighbour which you have not visited.

| | Walk | Standing at | Visited | Legal next |
| --- | --- | --- | --- | --- |
| This run | A, B, C | C | A, B | **D** |
| Partner run | A, D, C | C | A, D | **B** |

Same map, same place, same number of steps. Only the history is different. So when we exchange the "what is legal" part, we know what should happen: this run should start to prefer B.

**Early** is choice 3 and 4. **Late** is choice 5 and 6. At choices 1 and 2 no such pair can exist. A pair at choice 6 needs a map with at least 8 places.

## Two measurements

**1. Held: can we read it?** Both B and D are neighbours of C. One is legal, one is blocked. How often does our probe give the legal one the higher score? This is **pair ranking**. 0.5 is guessing.

Why so strict? A lazy probe which knows only the roads, and nothing about the walk, can look 95.7% correct with normal accuracy. In pair ranking it gets exactly 50%.

**2. Used: does the choice follow?** We exchange the legal part and measure how far q moves. See [section 5 of the basics](1_basics.md#5-the-score-q).

The exchange has two parts:

| Part | What it does | Is it legality? |
| --- | --- | --- |
| Difference | B goes up and D goes down in the reading of our probe | Yes, as far as the probe reads it well. **This is our main number** |
| Shared | B and D go up or down together | No. But it can move the choice, and then fool us |

## The trap of the coming answer

We read just before the model writes the next place. Maybe the name is already forming there. Then our probe reads the answer, not the rule. Three checks protect us:

1. Can the model's own next-word scores rank the pair equally well?
2. Is the probe right also in pairs where the model prefers the **same** place in both walks? There the coming answer cannot help it.
3. A version where every place gets a secret code **after** the walk. We read and swap before the codes appear. There the model cannot know what it must write.

## What each result would mean

| Reading, early to late | Swap effect, early to late | What we may say |
| --- | --- | --- |
| Stays the same | Falls | If all other rules pass too, H1 passes: legality is still readable, and the choice responds less |
| Falls also | Falls | Our reading of legality fades. We may **not** say "held, not used" |
| Not clear | Falls | Reading is not resolved, so H1 does not pass |
| Stays the same | Falls, and the whole place falls by a similar share | This place matters less late, for everything |
| Stays the same | Stays the same | No decline. We report it at the same size |
| Any | Only q falls, logits do not | Only the probability moved less. Maybe the model is only more sure |
| Any | Even the whole-place swap does nothing | Our tool failed. The test is unresolved |
| Any | Gets stronger | The opposite of our idea. We report it |

Look at the table again before you read any result. It stops us from telling a nice story after the fact.

**A worked number.** Early effect 0.30, late effect 0.10. Decline = early minus late = **+0.20**. A fall from 0.30 to 0.29 is too small. We need at least 0.05.

## The fair comparison

- **Equal lag.** Early and late choices use lags 1 and 2. So the blocked place is equally old.
- **What stays mixed.** On a walk which never comes back, choice number, number of visited places and text length grow together. So we say "at later choices", and never "because of time" or "because of length".
- **What we do not show.** The walks are written by us and are always correct. So we do not show that weaker use *causes* the mistakes when a model walks alone.

## The passing rule (H1)

For each model, all of these:

1. The effect falls by at least 0.05, and this is not chance.
2. Pair ranking is better than guessing, early and late.
3. Pair ranking is the same early and late, within 0.05. This needs an equivalence test. "We saw no difference" is not enough.
4. The three gates of the tool pass: the whole-place swap works, and two swaps which should do nothing do nothing.

At least **three of the four** models must pass. If one model clearly shows the opposite, the claim is cancelled.

## The other story: a wrong map

Maybe the model holds a wrong map and follows it perfectly. Then the driver is fine and the map is bad. [Dubray (2026)](../research/2_maps_and_planning.md#dubray) reports this for a small Othello model. So we let the models walk alone on the same maps. When one makes an illegal move, did the probe say that it believed this move to be legal, more than for other illegal moves at the same step?

## The numbers

| What | Number |
| --- | --- |
| Practice maps | 150 |
| Sealed maps | 900, of which 400 or more are used |
| Places in a map | 8 to 20, with about 5 roads each |
| Models | Qwen3.5 2B and 4B, Gemma 4 E2B and E4B |
| GPU time | 31 hours planned, and never more than 59.8 |
| Planned error level | 5%. Step 06 measures the real rate |

**Why small models?** We must open every layer and run tens of thousands of short jobs. The paper says this limit openly.

**Why sealed maps?** If we look at the final maps while we build the tool, we tune it to them without knowing. So the rules are frozen first, and the code refuses to open the sealed maps before that.

## What we may claim, and what not

We claim one small thing about four small models on made-up maps. The parts are known from other papers. In our searches we did not find one paper which does all of it together. That is a statement about our searches, not a proof.

**Never write:** "first to show that models know but do not act", "later choices cause mistakes", "this holds for all models".

The two bigger tests, warning and security, are [kept for later](../later/README.md).

Next: [questions people ask](4_questions.md), then [the work in order](../../TICKETS.md).
