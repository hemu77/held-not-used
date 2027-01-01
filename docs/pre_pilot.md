# The small first look at real models

**31 December 2026 and 1 January 2027. This is not a result of the paper.** Few maps, throwaway maps, a CPU, no GPU-hours. No sealed map exists yet.

> **The first version of this page was too positive.** On 31 December we wrote that the wording alone makes models ignore the rule, and we made it the main question. A Codex review asked hard questions, and on 1 January we tested again. With a **clear question** most of the effect is gone. So [the core plan](../registration/CORE_PLAN.md) is on hold.

## What we did

Maps with 12 places and 30 roads. Two walks which differ in one step, so that a place is free after one walk and visited after the other. All four models, at the pinned versions.

**"Changes with the rule"** is the fairer score which Codex asked for: when a place becomes legal, does its score go up against the other place? A fixed love for one letter cancels. 0.5 is guessing. We ask it to the model's own scores (**choice**) and to a small probe on maps which it has not seen (**probe**).

## 1. What went wrong on 31 December

Our question ended with "Answer with one letter". That is not clear enough. Gemma 4 E4B did not even answer with a letter (under 1% of its probability was on place names). With "Reply with only the letter of the next place. No other words." it does.

The same walk, "Your walk so far: A, B, C":

| Model | Maps, old and clear question | Choice, old question | Choice, clear question | Probe, both |
| --- | --- | --- | --- | --- |
| Gemma 4 E2B | 34, 24 | **0.29** | **1.00** | 1.00 |
| Gemma 4 E4B | 11, 10 | **0.00** | **0.99** | 1.00 |
| Qwen3.5-4B | 14, 7 | **0.36** | **1.00** | 1.00 |
| Qwen3.5-2B | 30, 20 | **0.88** | **0.80** | 1.00 |

So which place was visited is held inside in every case. With a clear question three of the four models also follow it. Only Qwen3.5-2B still does not follow it fully: 0.80 with the list, 0.52 with the bare line "Walk: A, B, C", and 1.00 with chat turns. One model is not enough for our main test, which needs three.

## 2. What is left with a clear question

The models still go wrong, but in another way: they choose a place **without a road** from where they stand.

| Model (maps) | Top choice legal, list | with "You are now at C" | one chat turn per move |
| --- | --- | --- | --- |
| Gemma 4 E2B (24) | **53%** | 92% | 91% |
| Gemma 4 E4B (10) | **80%** | 100% | not run |
| Qwen3.5-2B (20) | **72%** | 72% | 91% |
| Qwen3.5-4B (7) | **89%** | 82% | 98% |

Both changes add no new fact. And what can a probe read in the list wording?

| Model | Was it visited? | Where am I now? (in the wrong moves) | Is there a road from here? |
| --- | --- | --- | --- |
| Gemma 4 E2B | 1.00 | 0.83 | 0.62 |
| Gemma 4 E4B | 1.00 | 0.93 | 0.57 |
| Qwen3.5-2B | 1.00 | 0.92 | 0.64 |
| Qwen3.5-4B | 1.00 | 0.75 (16 moves only) | 0.58 |

First and last column: 0.5 is guessing. Middle column: 0.08 is guessing.

One possible story: the model holds where it was and where it is, but does not put them together to look up the roads. **This is an idea, not a finding.** The probe for roads is weak in every wording, also where the model is right (0.55 to 0.88). So "the road is not there" is not shown. The idea was also found after looking at these maps, so it needs new ones.

## 3. Early against late, the question before that

In ten of twelve combinations of a model and a wording the models followed the rule **more** at choices 5 and 6 than at 3 and 4. This used the old question and the older score.

## 4. Does the swap tool work?

Yes, in the cases which we tried. Replacing the whole state at the last token moved q by 0.60 in Qwen3.5-2B (layer 22, path wording), and by 0.27 and 0.79 in Gemma 4 E2B (layer 28, path and list). Later layers of Gemma were not tried.

## 5. Is it only the last two names?

No. The probe was trained mostly on places visited one or two moves ago. On places visited three or four moves ago it had 1.00 too, for nearly all wordings and models.

## What we learned for the plan

1. Use the clear question. Check that the answer is a place name.
2. Use the score in which a love for letters cancels (D-040).
3. Look at larger maps before the main question is fixed. With 12 places the models are often too good.

## Do it again

```bash
uv run --extra cpu python scripts/pre_pilot.py Qwen/Qwen3.5-2B --maps 20 --wordings "2 list, no lead-in" "4 list, now at" "7 chat turns"
```

`--ask vague` gives the question of 31 December. The tables above were made with throwaway scripts of the same days, on maps which this script also makes, and the score was checked with both on three files. The swap, the road probe and the "where am I" probe are not in the repo.
