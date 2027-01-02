# First looks at real models

**31 December 2026 to 2 January 2027. These are not results of the paper.** Throwaway maps, a CPU, no GPU-hours. No sealed map exists yet. We did this to find out which questions are worth asking. Two ideas died here, and that was the use of it.

## What died

| Idea | What we saw | Mistake behind it |
| --- | --- | --- |
| Models follow the rule less at later moves | In most of 19 combinations of model and wording they followed it *more* at choices 5 and 6 than at 3 and 4 | We had planned a whole paper before looking at one model |
| The wording alone makes models ignore the rule while they hold it | With "Answer with one letter" it looked huge. With "Reply with only the letter of the next place. No other words." three of four models followed the rule about visited places | An unclear question ([E-014](../ERRORS.md)) |
| "It knows where it is, and still goes wrong" in at least three of four models | Our rule, written before the run, asked for a reading above 0.75 (lower bound) in the wrong moves. We got 0.72, 0.56, 0.69 and 0.44 | None. The idea was wrong |

## What lives

All numbers below: clear question, 8 to 20 places, average degree 5, intervals are 95% over maps.

### Experiment 1, read

Share of legal moves. Maps: 50, 24, 40 and 24.

| Model | list | list + place | turns | turns + place | turns + place minus list |
| --- | --- | --- | --- | --- | --- |
| Gemma 4 E2B | 0.54 | 0.88 | 0.89 | 0.88 | **+0.34** [+0.26, +0.42] |
| Gemma 4 E4B | 0.75 | 0.98 | 0.98 | 0.99 | **+0.24** [+0.18, +0.31] |
| Qwen3.5-2B | 0.36 | 0.36 | 0.54 | 0.80 | **+0.44** [+0.36, +0.52] |
| Qwen3.5-4B | 0.73 | 0.77 | 0.85 | 0.88 | **+0.15** [+0.08, +0.22] |

What the wrong moves are, with the list. Shares of all moves:

| Model | back to a visited place | straight to the goal | not on the map | no road |
| --- | --- | --- | --- | --- |
| Gemma 4 E2B | 0.02 | **0.28** | 0.00 | 0.16 |
| Gemma 4 E4B | 0.01 | 0.06 | 0.00 | **0.18** |
| Qwen3.5-2B | 0.15 | 0.01 | **0.21** | **0.28** |
| Qwen3.5-4B | 0.01 | 0.01 | 0.00 | **0.25** |

In both Gemma models the "no road" places are often next to the place **before** the current one (0.61 and 0.79, by chance 0.38). As if the model were one step behind (an idea, without an interval yet). In the Qwen models this is not so.

What a small probe reads with the list, and with turns + place in brackets:

| Model | Where has it been (0.5 is guessing) | Where is it (about 0.05 is guessing) | Road from here (0.5 is guessing) | Road, the model's own scores |
| --- | --- | --- | --- | --- |
| Gemma 4 E2B | 1.00 (1.00) | 0.84 (1.00) | 0.61 (0.79) | 0.71 (0.90) |
| Gemma 4 E4B | 1.00 (1.00) | 0.80 (1.00) | 0.55 (0.88) | 0.80 (0.99) |
| Qwen3.5-2B | 0.99 (1.00) | 0.71 (0.99) | 0.64 (0.72) | 0.67 (0.80) |
| Qwen3.5-4B | 1.00 (1.00) | 0.66 (0.99) | 0.56 (0.67) | 0.76 (0.90) |

For roads the model's own scores are always better than our probe. So the probe for roads proves nothing, and the plan does not use it.

### Experiment 2, change

We exchange one direction, fitted to "x is free and y is visited" (difference of means), between the two walks of a pair. 12 maps. Effect on q = P(x)/(P(x)+P(y)), at the first layer where the whole state gives half of the full effect.

Effect of the whole state, then of our edit. "Share" is edit divided by whole state.

| Model, wording | layer | whole state | edit, direction from neighbours | share | edit, direction from places which are **not** neighbours | share |
| --- | --- | --- | --- | --- | --- | --- |
| Gemma 4 E2B, list | 24 of 35 | +0.52 | +0.39 | 0.75 [0.56, 0.96] | +0.26 | **0.50** [0.36, 0.67] |
| Gemma 4 E2B, turns + place | 24 of 35 | +0.23 | +0.08 | 0.36 [0.26, 0.48] | +0.04 | **0.16** [0.05, 0.27] |
| Qwen3.5-2B, list | 19 of 24 | +0.01 | 0.00 | none | 0.00 | none |
| Qwen3.5-2B, turns + place | 19 of 24 | +0.19 | +0.05 | 0.28 [0.22, 0.34] | +0.01 | **0.04** [0.02, 0.06] |

The same size of edit for two other places moved the choice by 0.02 or less everywhere.

**How to read it.** The first direction can also carry the coming answer: a free neighbour is a place where the model may go next. The second one is much less likely to, because its places are not next door. But it is made from older visits and used on recent ones, so it can miss a part. The truth is probably between the two. In Gemma 4 E2B a part stays (0.16, and 0.50 with the list), so there this direction moves the choice in part. In Qwen3.5-2B almost nothing stays. It can still use its memory in another direction, we did not find it. With the list, Qwen does not react to the visited places at all: even the two full walks differ by 0.00. We wrote before the second run what we would say in each case.

The first version used the direction of the probe and found almost nothing (0.12 at best). The reviewers said why, and the difference of means gave the table above. Exchanging the whole state of the good wording also repairs the list run in Gemma 4 E2B (+0.29 legal moves at layer 24 of 35), but there the state already holds the finished answer, so this says little.

### Experiment 3, warn

Gain in AUC from the inside, over output probabilities, choice number, map size, roads and free roads. List wording.

| Model | wrong moves | simple signs | with the inside | gain |
| --- | --- | --- | --- | --- |
| Gemma 4 E2B | 278 | 0.68 | 0.71 | +0.02 [+0.00, +0.04] |
| Gemma 4 E4B | 73 | 0.65 | 0.66 | +0.01 [-0.03, +0.05] |
| Qwen3.5-2B | 309 | 0.60 | 0.67 | +0.07 [+0.00, +0.13] |
| Qwen3.5-4B | 78 | 0.69 | 0.67 | -0.02 [-0.06, +0.01] |

Small or nothing. We expect a short "it adds little" in the paper.

### Experiment 4, mislead

Wording turns + place, 24 maps. How often does the model give up its own correct first choice?

| Model | false note | true note, other place | harmless note, same place | false minus harmless |
| --- | --- | --- | --- | --- |
| Gemma 4 E2B | 0.88 | 0.18 | 0.04 | **+0.84** |
| Qwen3.5-2B | 0.52 | 0.44 | 0.01 | **+0.51** |

After the false note 34% and 28% of these moves are illegal. Inside, Gemma 4 E2B follows the note: the free place is read above a visited one in 0.48 of the cases, before it was 0.85. In Qwen3.5-2B the reading stays (0.78, before 0.87). Qwen is also disturbed by a true note, so its number must be read together with that one.

## What can still go wrong

- Small numbers of maps. The two 4B-size models were tried only in experiments 1 and 3.
- The probes are small and had few maps. "Not readable" means not for these probes.
- Chat turns also show the model its earlier correct moves. So we compare wordings, and do not say which part of the wording helps.
- All maps were of the random type.

## Do it again

```bash
uv run --extra cpu python scripts/second_look.py run Qwen/Qwen3.5-2B --maps 40 --out read_2b.npz
uv run python scripts/second_look.py report read_2b.npz
uv run --extra cpu python scripts/third_look.py edit Qwen/Qwen3.5-2B --maps 12 --saved read_2b.npz --out edit_2b.json
uv run --extra cpu python scripts/third_look.py note Qwen/Qwen3.5-2B --maps 24 --out note_2b.npz
```

On two CPU cores this takes one to three minutes for each map. The saved activity (about 1.5 GB) was not kept, the scripts make it again. The tables for "one step behind", experiment 3 and the shares of experiment 2 were made with short throwaway analyses of these files. Steps 3 and 4 write them again as tested code. The first tries of 31 December used other scripts, which are not in the repo any more.

Runs were stopped some times because the memory was full, and went on with the same maps. Reading all prompts of a map together changed 5% to 6% of the top choices against reading them alone. This is rounding of bfloat16 when two places are almost equal.
