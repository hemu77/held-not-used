# The core paper: rules

This is the plan we follow now. Hemu chose it on 30 December 2026, after two reviews. It keeps the strongest part of [the full plan](PLAN.md): Test 1. The warning test, the security test, the Olmo pair and the extra appendix studies are kept for a later paper ([`docs/later/`](../docs/later/README.md)).

If this page and `PLAN.md` differ, **this page wins**. After the freeze (step 10) nobody changes it.

## 1. The question

On the same map, with memories of the same age: does a small language model respond **less** to a change in what is legal at later choices, while the legality can still be read inside it?

- Map with a start and a goal. Rule: go to a neighbour which was not visited. A walk stops at the goal.
- Example: roads A-B, A-D, B-C, D-C, B-G, D-G. After A, B, C the legal move is D. After A, D, C it is B.
- Early is choice 3 and 4. Late is choice 5 and 6.

## 2. Models

Qwen3.5-2B, Qwen3.5-4B, Gemma 4 E2B, Gemma 4 E4B. All four stay in the count, also if one fails.

## 3. Maps and pairs

- 150 practice maps. 900 sealed maps. The first 400 eligible sealed maps in a seeded order are used. If step 06 shows that the power is too low, we take more maps, decided **before** the freeze. The limit allows all 900, with the reserve.
- 8 to 20 places. A pair at choice 6 needs 8: six visited places, one more legal place, and the goal.
- **Matched pair:** same map, same place, same number of steps, same number of legal moves, one place exchanged each way, equal lag in both directions. The goal is never inside the walk.
- **From each map:** choice 3 with lag 1, choice 4 with lag 2, and two late pairs. A seeded coin decides: about half of the maps give choice 5 with lag 1 and choice 6 with lag 2. The other half give choice 5 with lag 2 and choice 6 with lag 1. So both late choices are always there.
- Three wordings, two directions. That is 400 × 4 × 3 × 2 × 4 = 38,400 prompts for the matched pairs. Null pairs and shams come on top. Step 08 times them.
- The 150 practice maps are split one time by a seed: 75 to fit the probe, 25 to choose the layer, 50 to test.
- The pairs come from different walks on one map. So we write "at later choices on the same map", not "along one walk".

## 4. Held: can we read it?

**The score is pair ranking.** In a matched pair, both places are neighbours of the current place. One is legal, one is blocked. How often does the probe give the legal one the higher score? Ties count half. 0.5 is guessing.

Why not normal accuracy: a probe which knows only the map, and nothing about the walk, can reach 95.7% balanced accuracy on some maps. On pair ranking it gets exactly 50%. The test `test_the_neighbour_shortcut_fools_accuracy_but_not_ranking` shows it.

**The coming-answer check.** At the last token the probe may only read the name which the model is about to write. So we always show:

1. The same ranking from the model's own next-token scores.
2. The probe's ranking on pairs where the model prefers the **same** place in both walks, scored in both walks. A probe which knows only the roads gets 0.5 there, and a probe which only reads the coming answer also gets 0.5. It passes if the one-sided 95% lower bound over maps is above 0.5, with at least 50 maps. With fewer maps it is "not resolved".
3. The answer-code check, on practice maps: the prompt gives each place a random code **after** the walk. We read and swap **before** the codes are shown. There the model cannot know which **token** it must write. It may still have chosen the place already. So this check excludes the token story only.

If 2 fails or is not resolved, we do not write "held". If the 95% interval of the swap effect in 3 includes zero, we do not write "used legality". We also do not write "not used", because later words can look at the walk again.

## 5. Used: does the choice follow?

- **Place:** one layer, at the last token before the move, chosen on practice maps. If one layer does nothing there, a band of layers, fixed before the freeze.
- **Score:** `q = P(d) / (P(d) + P(r))`, where d is legal in the partner walk and r is legal in this walk. The effect is q after the swap minus q before it.
- **The swap has two parts.** The *difference* part exchanges which of the two places is legal. The *shared* part moves both readings up or down together, and says nothing about which one is legal. **Our main number uses the difference part only.** We also show the shared part, both together, and the whole place. Code: `split_swap`.
- If the two directions are not independent (rank below two), the case is counted separately.
- **Order of averages:** directions and wordings inside each choice. Then **early minus late** inside each lag. Then the two lags. Then all maps with equal weight. An effect which goes from 0.30 to 0.10 is a decline of **+0.20**.

**Checks of the tool**

| Check | Must show |
| --- | --- |
| **Gate 1.** Whole-place swap | One-sided 95% lower bound above 0.30, early and late |
| **Gate 2.** Null pairs: two histories with the **same** legal moves. Choices 4, 5 and 6. The compared places, one legal and one blocked neighbour, are fixed before the run | Difference part: 90% interval within ±0.02 early and late, and early minus late within ±0.025. A bigger error could look like a decline |
| **Gate 3.** Sham at choice 3, where null pairs cannot exist: the donor is the same walk in another wording | Same limits as gate 2 |
| Random directions of the same size, and the null swap of the whole place | No limit. Shown next to the real effect |
| Late fit: the probe fitted again on late practice choices, both fits used on the sealed maps | No limit. It decides which sentence we may write (section 9) |

Step 06 checks with made-up data if the limits of gates 2 and 3 can be reached. They can change only before the freeze.

**Words we may use.** "Less sensitive" only if the logit change also falls, at equal starting gap, equal probe margin and equal swap size. If only q falls, we write "the probability moved less".

## 6. The rule for a yes (H1)

One main claim, error level 0.05. For each model all of these must hold:

1. The decline is at least 0.05, and a one-sided paired bootstrap over whole maps says that it is above zero.
2. Pair ranking is above 0.5 in both windows.
3. Pair ranking is the same in both windows, within ±0.05, by two one-sided tests.
4. The three gates of section 5 pass, each at its own level.

The model's p-value is the largest of the p-values of parts 1, 2 and 3. A gate which fails or is missing sets p = 1. A gate which passes does not change p. All other checks are not part of H1. They decide which sentence we may write. Holm's rule runs over the four models. **At least three of the four must pass.** If one model's 95% interval for the decline is fully below zero, the claim is cancelled.

The 5% is a nominal level. Step 06 stress-tests it with rare and missing cases, and reports what it really is.

**Box replication (H1b)** counts only if H1 passes: the same swap in a box puzzle, on Qwen3.5-4B and Gemma 4 E4B. Its rule (number of puzzles, early and late, limits, swap place) must be written here before the freeze. If it is not ready on 13 January, the box part is taken out.

## 7. The other explanation: a wrong map

On the same maps, the models also walk alone. When a model chooses an illegal move, does the probe say that it believed this move to be legal, more than for other illegal moves at the same step? The number is: the share of chosen illegal moves which the probe calls legal, minus the same share for other illegal places of the same type (road or no road, visited or not). A 95% lower bound above 0.20 **fits with** a wrong map. It also fits with a probe which reads the coming answer, so we say "wrong map" only if check 2 of section 4 passed. With fewer than 50 maps with a mistake it is "not resolved". As a second check we use pairs of walks which end in different states, and a continuation which is valid from only one of them. Small, the same maps, the same models.

## 8. GPU hours: never more than 59.8

| Work | Hours |
| --- | --- |
| Set up, pilot, timing, choice of the swap place (steps 07 to 09) | 12 |
| Main run: four models, checks and free walks (step 11) | 17 |
| Box replication (step 12) | 2 |
| **Planned** | **31** |
| Reserve, only with a written yes from Hemu | 28.8 |
| **Maximum** | **59.8** |

These are estimates. Nothing is timed yet. Before each run: hours used + hours needed must stay under 31. If not, stop and ask Hemu. We never add runs to chase a better p-value.

## 9. What we say for each result

The first row which fits is the one we write.

| Result | We write |
| --- | --- |
| H1 passes, but check 2 of section 4 fails or is not resolved | The choice responds less to an edit along our probe. We do not say legality |
| H1 passes, but with the late fit the decline is less than half as big | The code moved |
| H1 passes, but the whole-place effect falls by at least half as big a share as the difference part | This place matters less late, for everything |
| H1 passes, but the logit decline at equal gap, margin and swap size is not above zero, or cannot be compared | The probability moved less |
| H1 passes, and none of these is true | At later choices, on the same maps, the choice responds less to a legality edit while legality stays readable |
| Reading falls too | Our reading of legality fades. Not "held, not used" |
| No decline | The response does not fall by 0.05 or more in our setting. Reported at the same size |
| A tool check fails | The test is unresolved for that model |

## 10. What we do not claim

That later choices **cause** mistakes in free walks. That length, number of visited places or time is the reason, because they grow together. That it holds for large models, other languages or real tasks. That "held but not used" is a new idea.
