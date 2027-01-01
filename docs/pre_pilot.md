# The small first look at real models

**31 December 2026. This is not a result of the paper.** It is why the main question changed. Few maps, throwaway maps, a CPU, and no GPU-hours. No sealed map exists yet.

## What we did

Three of our four models (Qwen3.5-2B, Qwen3.5-4B, Gemma 4 E2B) at the pinned versions. Gemma 4 E4B was not run. Maps with 12 places and 30 roads. Pairs as in [the core plan](../registration/CORE_PLAN.md), section 3: one step differs, the goal is not next door. We gave the same walk in different wordings and asked for the next place. Nothing inside the models was changed, except in the last table.

**Choice ranking:** how often do the model's own scores put the legal place above the blocked one? **Probe ranking:** how often does a small probe do it, on maps it has not seen? 0.5 is guessing for both.

## 1. Same walk, two wordings

| Model (maps) | Wording | Choice ranking | Probe ranking | Top choice is legal |
| --- | --- | --- | --- | --- |
| Qwen3.5-2B (34) | path, "A -> B -> C ->" | 0.92 | 0.95 | 94% |
| | list, "Your walk so far: A, B, C" | **0.68** | **0.89** | 35% |
| Qwen3.5-4B (14) | path | 0.98 | 0.92 | 96% |
| | list | **0.47** | **0.82** | 19% |
| Gemma 4 E2B (34) | path | 0.94 | 0.99 | 97% |
| | list | **0.38** | **0.95** | 16% |

In the list wording the models mostly do not follow the rule, and Gemma even prefers the blocked place. The probe can still read which place is legal. **The reading also falls a little**, by 0.04 to 0.10. So we do not write "equally well", and H1 asks that the choice falls much more than the reading.

The two Gemma and 4B rows come from an older version of the analysis, which fits the probe also on random walks. `scripts/pre_pilot.py` gives 0.98 (list) and 0.96 (path) for the Gemma probe from the same saved data. So differences of a few points in the probe ranking mean nothing here.

## 2. Eight wordings

12 other maps. "Following" is q when the place is legal minus q when it is blocked, so 1 is perfect and below 0 is the wrong way round. "On places" is the share of the probability on place names.

| Wording | Qwen3.5-2B: following | on places | Gemma 4 E2B: following | on places |
| --- | --- | --- | --- | --- |
| 1 list, answer starts with "Next place:" | -0.07 | 0.39 | 0.80 | 0.97 |
| 2 list, free answer | 0.18 | 0.91 | **-0.22** | 0.89 |
| 3 "Visited places, not allowed any more" | 0.48 | 0.62 | 0.86 | 0.99 |
| 4 list, "You are now at" | 0.19 | 0.56 | 0.61 | 0.99 |
| 5 path continues | **0.75** | 1.00 | **0.94** | 1.00 |
| 6 path in the question | -0.12 | 0.36 | 0.66 | 0.99 |
| 7 one chat turn per move | 0.48 | 0.96 | 0.48 | 1.00 |
| 8 a sentence | 0.10 | 0.23 | 0.38 | 0.95 |

Our rule needs at least 0.80 of the probability on places. In Qwen3.5-2B only wordings 2, 5 and 7 pass it. So small things, such as how the answer starts, matter a lot, and not in the same way for each model.

## 3. Early against late, our old main question

We looked at 12 combinations of a model and a wording. In ten the model followed the rule **more** at choices 5 and 6 than at 3 and 4. In one there was no clear difference, and in one a small fall which could be chance. The old claim needed a fall of at least 0.05 in three of four models. So we stopped asking it as the main question.

## 4. Does the swap tool work?

We replaced the whole state at the last token by the state from the other walk of the pair, at a few layers (12 maps).

| Model | Wording | Effect on q at the best layer we tried |
| --- | --- | --- |
| Qwen3.5-2B | path | 0.60, layer 22 |
| Gemma 4 E2B | path | 0.27, layer 28. Later layers were not tried |
| Gemma 4 E2B | list with "Next place:" | 0.79, layer 28 |

So the choice can be moved at the last token. In Gemma the right layer is later than 28 for the path wording. Step 09 must look there. H2 may be harder in Gemma than in Qwen.

## What can still go wrong

- With few maps every number can move. Qwen3.5-4B had only 14.
- The reading in the weak wording of Qwen3.5-4B was 0.82. H1 needs a lower bound above 0.75. The real probe gets more maps for the fit, but it can fail.
- The same kind of map was used everywhere. The real maps have 8 to 20 places.
- A reviewer can say: "the list wording is only a bad prompt". Our answer: yes, and the model still knows the legal move inside. That is the point. So we show all eight wordings.

## Do it again

```bash
uv run --extra cpu python scripts/pre_pilot.py Qwen/Qwen3.5-2B --maps 34 --wordings "2 list, no lead-in" "5 path continues"
```

It took about 15 minutes on two CPU cores. Qwen3.5-2B, both rows of table 1, was made with exactly this. Table 4 and the other rows were made with throwaway scripts of the same day, which are not in the repo.
