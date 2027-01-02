> Old. The plan is now [one page](../CORE_PLAN.md).

# The core paper: rules

> **ON HOLD since 1 January 2027. Do not freeze this, and do not build the judge from it.** With a clearly asked question the main effect of this page is mostly gone, see [the first look](../../docs/first_looks.md). Steps 01, 02 (pairs only), 03 and 07 go on, because every version of the paper needs them. Hemu decides about the main question (D-035).

Version of 31 December 2026. It keeps the tools of the plan of 30 December, but the **main question changed**, because a small test on real models went against the old one. The story and the numbers are in [the pre-pilot page](../../docs/first_looks.md). Nothing was frozen before this change.

If this page and [`PLAN.md`](PLAN.md) differ, **this page wins**. After the freeze (step 10) nobody changes it.

## 1. The question

The same walk on the same map can be written in two ways. In both, a probe can read which move is legal. Does the model **follow** the rule equally well in both?

- Rule: go to a neighbour which was not visited. A walk stops at the goal.
- Example: roads A-B, A-D, B-C, D-C, B-G, D-G. After A, B, C the legal move is D. After A, D, C it is B.
- Two ways to write the same walk: "Your walk so far: A, B, C" and "A -> B -> C ->".

**In one sentence:** the map, the walk and the rule stay the same, only the writing changes. If the reading stays and the choice changes, the model held the rule and did not use it.

## 2. Models

Qwen3.5-2B, Qwen3.5-4B, Gemma 4 E2B, Gemma 4 E4B. All four stay in the count, also if one fails.

## 3. Maps, pairs and wordings

**Maps.** 150 practice maps, 900 sealed maps. The first 400 eligible sealed maps in a seeded order are used. 8 to 20 places, average degree 5. The 150 practice maps are split one time by a seed: 75 to fit the probe, 25 to choose the layer, 50 to choose the wordings and test.

**Matched pair.** Two walks on one map which differ in **exactly one step**. They end at the same place. In one walk place x is legal and y is blocked, in the other it is the other way round. Same number of steps, of legal moves and of blocked neighbours. The goal is never in the walk, and **never a neighbour of the current place**.

**Same question, longer walk.** From each map: choice 3 with lag 1, choice 4 with lag 2, and two late pairs. A seeded coin gives half of the maps choice 5 with lag 1 and choice 6 with lag 2, the other half the opposite. Inside each lag, the early and the late pair have the same current place, the same x and y and the same number of blocked neighbours. So early and late differ only in the length of the walk.

**Wordings.** A bank of eight wordings is written in step 02 and never extended after the pilot. All give the same map, walk, rule and goal. On the 50 practice test maps we choose, **for each model**, the wording with the highest choice ranking (**strong**) and the lowest (**weak**), see section 5. A wording can be chosen only if the model puts at least 0.80 of its probability on place names. The sealed maps are new, so the choice cannot flatter the result. All eight are shown in a table.

**Size.** 400 maps × 4 pairs × 2 walks × 2 wordings × 4 models = 25,600 prompts. The other six wordings run on the first 100 maps, without any edit inside the model: 19,200 short prompts.

## 4. Held: can we read it?

**Pair ranking.** Inside one walk, x and y are both neighbours. One is legal, one is blocked. How often does the probe give the legal one the higher score? Ties count half, 0.5 is guessing. A probe which knows only the roads gets exactly 0.5. The same kind of probe is fitted for each wording, on the same practice maps.

**Is it only the coming answer?** At the last token the probe may read the name which the model is about to write. Then the probe could not be right more often than the model's own scores. H1 part 3 tests exactly this.

**One more look.** The probe fitted in the strong wording is also tried in the weak wording, and the other way round. It shows if the same code is there. No limit.

## 5. Used: does the choice follow?

**Choice ranking, the main number.** The same question as for the probe, asked to the model's own next-token scores: how often does the legal place get the higher score than the blocked one? So reading and choice stand on **one scale**: 1 is perfect, 0.5 means that the walk does not matter, below 0.5 the model prefers the blocked place. This needs no edit inside the model.

**Following, the second number.** `q = P(x) / (P(x) + P(y))`. Following = q when x is legal minus q when x is blocked, in a matched pair. It shows how strongly the choice moves. We also show how often the top choice is legal, and the probability of illegal moves: already visited, and no road.

**The swap.** To see where the difference comes from, we exchange the legality reading between the two walks of a pair, at one layer, at the last token before the move. The layer is chosen on practice maps and is the same for both wordings. The edit has two parts: the **difference** part exchanges which place is legal, the **shared** part moves both readings together and is not legality. Our number is the difference part. Code: `split_swap`.

**Checks of the swap**

| Check | Must show |
| --- | --- |
| **Gate 1.** Whole-place swap | One-sided 95% lower bound above 0.30 in the strong wording. In the weak wording it is only shown |
| **Gate 2.** Null pairs: two walks with the **same** legal moves which differ in one step. Choices 4, 5 and 6 | Difference part: 90% interval inside ±0.05 in each wording, and strong minus weak inside ±0.025 |
| Random directions of the same size | No limit. Shown next to the real effect |
| How much of the swapped reading is still there some layers later | No limit. Later layers can look at the walk again and undo the edit. Then we do not say "used less" |

For null pairs q has the blocked place on top, because both walks have the same legal place.

**Order of averages:** two walks, then choices inside each window, then windows, then all maps with equal weight.

## 6. The rules for a yes

**H1, the main claim.** For each model all three must hold on the sealed maps:

1. **Held.** In the weak wording, pair ranking of the probe has a one-sided 95% lower bound above **0.75**.
2. **Not followed.** Choice ranking is at least **0.10** lower in the weak wording than in the strong one, and a one-sided paired bootstrap over whole maps says that the fall is above zero.
3. **Not explained by the reading.** The fall of the choice ranking is at least **0.10** bigger than the fall of the probe ranking, and the same bootstrap says that this difference is above zero.

The p-value of a model is the largest p-value of its parts. Holm runs over the four models at 0.05. **At least three of four must pass.** H1 needs no edit inside the model, so a broken swap cannot break it. A missing part counts as p = 1.

**Worked example.** Choice 0.94 to 0.38 is a fall of 0.56. Probe 0.99 to 0.95 is a fall of 0.04. The difference is 0.52, so part 3 holds.

**May we write "equally well"?** Only if the probe ranking is the same in both wordings within ±0.05, by two one-sided tests. Else we write "still clearly readable", with both numbers.

**H2, the reason.** Tested only if H1 passes, so it costs no error level. The difference-part swap moves the choice more in the strong wording than in the weak one (one-sided, above zero), and gates 1 and 2 pass. Holm over four models, three must pass. If H2 fails, H1 still stands: we know that the rule was held and not followed, and not where it was lost.

**Early and late.** Choice ranking, following and probe ranking at choices 3 and 4 against 5 and 6, in both wordings. Reported with intervals, in both directions, no claim. Raw error rates are never compared between early and late, because a random move is already illegal more often late.

**Box replication** counts only if H1 passes: the same two-wording test with objects in boxes, on Qwen3.5-4B and Gemma 4 E4B. Its details are written here before the freeze. If it is not ready on 13 January, it is taken out. It is the first thing we cut.

## 7. The other explanation: a wrong map

Maybe the model follows its inside map, but the map is wrong. The models walk alone on the same maps, in both wordings. When a model chooses an illegal move, does the probe call this place legal more often than other illegal places of the same type at the same step? A 95% lower bound of the difference above 0.20 **fits with** a wrong map. With fewer than 50 maps with a mistake it is "not resolved". That can happen in the strong wording.

## 8. GPU hours: never more than 59.8

| Work | Hours |
| --- | --- |
| Set up, pilot, timing, wordings, choice of the swap place (steps 07 to 09) | 12 |
| Main run: four models, checks and free walks (step 11) | 17 |
| Box replication (step 12) | 2 |
| **Planned** | **31** |
| Spare, only with a written yes from Hemu | 28.8 |
| **Maximum** | **59.8** |

These are estimates, not timed on a GPU. Before each run: hours used + hours needed must stay under 31. If not, stop and ask Hemu. We never add runs to chase a better p-value.

## 9. What we say for each result

| Result | We write |
| --- | --- |
| H1 passes, and the reading is the same within ±0.05 | The model holds which move is legal equally well in both wordings, and follows it less in one |
| H1 passes, and the reading is not shown to be the same | Which move is legal is still clearly readable in the weak wording, and the choice follows it much less. Both numbers in the same sentence |
| H1 and H2 pass | Also: the same edit of legality moves the choice less in the weak wording |
| H1 and H2 pass, but the swapped reading fades faster in later layers in the weak wording | Later layers undo the edit more. We do not say "used less" |
| The choice falls, but the reading falls nearly as much, or is under 0.75 | The weak wording also hurts the reading. Not "held, not used" |
| The choice does not fall by 0.10 | In our setting the wording does not matter for following. Reported at the same size |
| A tool check fails | H2 is unresolved for that model. H1 is not touched |

## 10. What we do not claim

That we are the first to see that models know and do not act, or that wording matters. Both are known. That one wording is best for all models. That it holds for large models, other languages or real tasks. That later choices are worse.
