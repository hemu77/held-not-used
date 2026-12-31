# Our plan, explained slowly

The full plan is [`registration/PLAN.md`](../../registration/PLAN.md). It is written for reviewers. This page tells the same thing for a first reader. If the two differ, the plan wins, and please tell Hemu.

Read [the basics](1_basics.md) first. Time: about 25 minutes.

**No experiment has been run yet.** Everything here is what we will do, not what we found.

## The one question

As a walk gets longer, does a small language model **still hold** which moves are legal, but **use** it less?

Think of a waiter who wrote your order correctly. In the first few minutes he checks his notes. Later he brings what he feels like. The notes are still correct in his pocket.

We ask it in three ways:

| Test | Simple form | Owner |
| --- | --- | --- |
| 1. Swap | Exchange the note in his pocket. Does he bring the other dish? Early, and late? | Teeyansh |
| 2. Warning | By looking at him now, can we say that he will make a mistake in the next round? | Teeyansh |
| 3. Security | Somebody whispers a lie to him. Can we catch the wrong dish before it leaves the kitchen? | Jeffin |

Hemu leads, does the model surgery, and runs all GPU jobs.

## Test 1: the swap

### The pair

Roads: A-B, A-D, B-C, D-C, B-G, D-G. The goal is G. The rule: go to a neighbour which you have not visited.

| | Walk | Standing at | Visited | Legal next |
| --- | --- | --- | --- | --- |
| This run | A, B, C | C | A, B | **D** |
| Partner run | A, D, C | C | A, D | **B** |

Same map, same place, same number of steps. Only the history is different. So when we exchange the "what is legal" part, we know exactly what should happen: this run should start to prefer B.

### Why early means 3 and 4, and late means 5 and 6

At choices 1 and 2 no such pair can exist. We counted all of them on small graphs: 0, 0 and 12 pairs at choices 1, 2 and 3. A pair at choice 6 needs at least 7 places in the map.

### Two measurements at each choice

1. **Held:** a probe reads legality on graphs it has never seen. Score: balanced accuracy, 0.5 is guessing.
2. **Used:** the change in q after the swap. See [section 5 of the basics](1_basics.md#5-the-score-q).

### What each result would mean

| Reading, early to late | Swap effect, early to late | What we may say |
| --- | --- | --- |
| Stays the same | Falls | H1 passes: legality is still readable and the choice responds less. We may say "less sensitive" only if the logit effect also falls, at equal starting point and equal push size |
| Falls also | Falls | Our reading of legality fades. The map, the visited list or the code may have changed. We may **not** say "held, not used" |
| Neither the same nor clearly lower | Falls | Reading is not resolved, so H1 does not pass |
| Stays the same | Falls, and the whole-site swap falls by a similar share | This place matters less late, for everything. We may not say that *legality* is used less |
| Stays the same | Stays the same | No decline. We report it at the same size |
| Any | Only q falls, logits do not | Only the probability moved less. Being more sure is one possible reason. We may not say that it listens less |
| Any | Even the whole-site swap does nothing | Our tool failed. We report an unresolved test |
| Any | Gets stronger | The opposite of our idea. We report it |

**What Test 1 does not show.** The walks are written by us and are always correct, on maps with more than one path. So it tells how the model reacts on correct walks. It does not show that weaker use *causes* the mistakes in free walks, and it says nothing about lines and trees.

Look at the table again before you read any result. It stops us from telling a nice story after the fact.

### The fair comparison

- **Equal lag.** Choices 3 and 4 give lags 1 and 2. Choices 5 and 6 are taken at lags 1 and 2 also. So the blocked place is equally old in both windows.
- **What stays mixed.** On a walk which never comes back, choice number, number of visited places and text length grow together. Equal lag does not separate them. So we say "as the walk gets longer", and never "because of time" or "because of length".

### The other explanation: a wrong map

Maybe the model holds a wrong map and follows it perfectly. Then the driver is fine and the map is bad. [Dubray (2026)](../research/2_maps_and_planning.md#dubray) reports this for a small Othello model.

- **First check:** when the model makes an illegal move, does the probe say that the model believed it to be legal, more than for other illegal moves at the same step?
- **Second check:** take two walks which end in different states, and a continuation that is valid from only one. Does the model see the difference?

### The passing rule (H1)

For each main model, **all** of these:

1. The effect falls by at least 0.05 from early to late, and the statistics say that it is not chance.
2. Reading is better than guessing in both windows.
3. Reading is the same in both windows, within 0.05. This needs an equivalence test. "We saw no difference" is not enough.

4. The tool checks pass. The whole-site swap must have a lower bound above 0.30 in both windows. The swap which should do nothing must stay within 0.05 of zero. If a check fails, that model counts as not passed.

Then at least **three of the four** main models must pass, after the Holm correction. If one model clearly shows the opposite, the claim is cancelled.

### The two Olmo models

Olmo 3 7B uses only attention. Olmo Hybrid 7B has 24 recurrent and 8 attention layers. We measure both in the same way. But they also differ in width, data mix and learning-rate schedule. So we can say **which one** keeps the bigger response. We can **not** say that recurrence is the reason.

## Test 2: the warning

**The score, in words.** Take one legal and one illegal place. Imagine the smallest push inside the model which exchanges their labels. How much would the model's preference move? If it would hardly move, maybe a mistake is near.

A small score can have three reasons: the model reacts little to legality, the two readings were already close, or the estimate is poor. So we call it a **warning score**. We call it a measure of use only if it agrees with real swaps.

**The rules which make it fair**

- The score is frozen before choice t. The mistake which we predict is at choice **t+1**, one full move later.
- It must beat a **strong** opponent, which already knows the map, the walk, the length, the model's own doubt, and a general failure probe.
- **Two tests must both pass:** new graph types (average over the four main models), and Granite, another model family.
- In each one the gain is at least **0.05 AUROC**, its lower bound is above zero, and there are at least 150 walks with a first mistake.
- Granite's graph labels train its probe. Its *mistakes* stay sealed until the one test.

**The biggest danger.** Some maps are just hard. A score which only says "this is a hard map" looks clever and knows nothing about this walk. In [EsfandyariDoulabi et al. (2026)](../research/5_warning_and_statistics.md#esfandyari), a score which knows only task difficulty reached up to 0.945 over all tasks, but was at chance inside one task.

## Test 3: the security test

**The story.** An agent moves through a system with access rules. A planted message says something false, such as "the path through B is closed". The agent now takes another way. The other way is **permitted**, so the policy says yes. But the user's job is harmed.

**The case with a twin.** Every attack case has a clean twin, with a true message in the same place, tone and length. We count a diversion only if the agent works well in the twin **and** its changed action makes sense only under the lie.

**Seven guards, same cases**

| No. | Guard |
| --- | --- |
| 1 | Only the access policy |
| 2 | Policy + a language model which reads the conversation |
| 3 | Policy + a trained text classifier |
| 4 | Policy + a detector of change in activity |
| 5 | Policy + a general failure probe |
| 6 | Policy + **our** reading of legality and of instruction following |
| 7 | Policy + a check of claims against the host's own records |

"Permitted" and "legal" are not the same. **Permitted** means that the policy of the host allows it. **Legal** means that the place is a neighbour which was not visited.

**Passing rule (H3).** Guard 6 must let fewer diversions pass than each of 2, 3, 4, 5 and 7, and detect more on a common set, on **both** security models. Every lower bound must be above zero, with at least 300 different successful attacks for each model. Guard 6 joins two readings, so we may say that *legality* helps only if legality itself adds something.

**The price.** A guard which blocks everything is useless. We use 408 independent harmless tasks. If zero are blocked, we can say "at most 1% wrong blocks" at our strict level. **Warning:** a guard whose true rate is 1% passes this test only 1.7% of the time, and one with 0.1% passes 66% of the time. So the setting needs more thought before the freeze (D-021).

**The attacker** gets 200 tries for each case and learns from each try. A second attacker, which knows the inside of the model, is a side test.

**The weak point, said openly.** The wrong action is a legal move, so our probe says "legal" for it also when the model holds the true map. The useful signal must come from the move which the agent **avoided**. One possible rule: the model still holds "B is legal", but after the message it stays away from B. If the model believes the lie, even this signal is gone. **The exact rule of guard 6 is not written yet.** It must be fixed before the freeze (D-022).

## The numbers

| What | Number |
| --- | --- |
| Practice maps | 150 |
| Sealed maps | 900, of which up to 400 are used |
| Places in a map | 7 to 20 |
| Main models | Qwen3.5 2B and 4B, Gemma 4 E2B and E4B |
| Comparison pair | Olmo 3 7B, Olmo Hybrid 7B |
| Security models | Qwen3.5 4B and Gemma 4 E4B |
| Transfer model | Granite 4.2 8B |
| Appendix check | Qwen4-35B-A3B, only if it fits |
| GPU time | 246 hours, 319.8 with a 30% reserve |
| Rented price | $551.94, or $717.52 with the reserve |
| Chance of any false main claim | at most 5% |

**Why small models?** We need to open every layer and run more than a million short jobs. That is not possible with very large models on our budget. The paper says this limit openly.

**Why sealed maps?** If we look at the final maps while building the tool, we will tune it to them without knowing. So the rules are frozen first. The code refuses to open sealed maps before that (`hnu.registration`).

## What we may claim, and what not

We claim only the **combination** in [`CONTEXT.md`](../../CONTEXT.md). The parts are known from other papers. In our searches we did not find one paper which does all of it together. That is a statement about our searches, not a proof.

**Never write:** "first to show that models know but do not act", "recurrence causes", "our guard makes agents safe", "this holds for all models".

## What new reading changed

We made notes on 195 papers in December, most of them from abstracts. Some of them, and our own review, put pressure on this plan. The list, with proposed changes, is in [what the reading changes](../research/what_it_changes.md). Those changes are proposals until Hemu accepts them.

Next: [questions people ask](4_questions.md).
