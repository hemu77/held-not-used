# Questions people ask

Search here first (Ctrl+F). If your question is missing, open an issue with the "Question or idea" form. When it is answered, add it here. Then the next person will not be stuck.

## About the idea

**Is this not already known?**
"Models know but do not act" is known. See [Luo et al.](../research/1_held_or_used.md#luo) and [Okcu et al.](../research/1_held_or_used.md#okcu). That wording matters is also known, see [Sclar et al.](../research/3_probes_and_swaps.md#sclar2024format). What we did not find is one study which keeps the map, the walk and the rule the same, changes only the wording, and measures the reading, the following and the force of a legality edit together. The search was good but not complete.

**Why did the main question change on 31 December?**
Because [a small first look](../pre_pilot.md) at real models said that the old idea (weaker at later moves) was probably wrong, and showed a much bigger effect of the wording. Nothing was frozen yet, so we may change it, and we say so openly.

**What is the difference between "held" and "used", in one line?**
Held: *we* can read it. Used: when we change it, the *model's choice* changes.

**Is it not simply forgetting?**
It could be. That is why reading is measured at every choice. If reading also falls, we must say "our reading of legality fades", as [Pereira and Zuidema](../research/1_held_or_used.md#pereira2026) report for a puzzle.

**The visited places are written in the prompt. What is there to forget?**
Nothing is hidden from the model. It can look back at any time. The question is whether it does so when it chooses.

**Why graphs and not real tasks?**
On a graph we know the correct answer for every move, so there is no argument about what is right. The price is that the task is not real life. We say so in the paper.

**Why must a walk not visit a place twice?**
Because then the *history* decides what is legal. Two walks to the same place can have different legal moves. Without this rule there is no matched pair.

**What if the result is "no"?**
We report it at the same size. The plan has a sentence ready for each result. See [the table](3_our_plan.md#what-each-result-would-mean).

## About the method

**Why pair ranking and not normal accuracy?**
A probe which knows only the roads can reach 95.7% accuracy on some maps. It knows nothing about the walk. In pair ranking it gets 50%. The test in `tests/test_graphs.py` shows it.

**Why is the swap cut into two parts?**
Only the difference between the two places is legality. If both go up together, that is something else, and it can still move the choice.

**Why swap and not delete?**
Deleting breaks many things together, so a fall proves little. In the professor's paper, removing heads also damaged what a probe could read. A swap puts in a value from a real run, so it usually breaks less. The mix of two runs can still be unnatural, so we also report how far it is from normal activity.

**Why only along two directions?**
We want to change only "D is legal" and "B is legal". Changing everything is our control, not our main test.

**What if the probe's directions are not the ones the model uses?**
A real risk. In [Fadnavis](../research/3_probes_and_swaps.md#fadnavis2026angle), the directions which a probe read were no closer to the important ones than random directions. So a zero result means "this readout is not used", not "legality is not used". The whole-site swap and searched directions are there to help us.

**Why one layer?**
It is the cleanest test. But one layer may be too little. [Arghal et al.](../research/1_held_or_used.md#arghal) changed one layer at a time and the action changed in 0 of 456 runs. If this happens on practice maps, we use a band of layers, fixed before the freeze.

**Why a percentage *and* logits?**
A very sure model may hardly move in percentage after a small push, even if it listens. See [the basics](1_basics.md#5-the-score-q).

**Could the probe simply read the answer which the model is about to give?**
Yes, this is a real danger (D-020). So we compare with the model's own next-token scores, and we look mostly at the weak wording, where the coming answer is often wrong and the probe can still be right. See [the trap of the coming answer](3_our_plan.md#the-trap-of-the-coming-answer).

**What is "lag" and why does it matter?**
How many steps ago the blocked place was visited. If late choices always had older memories, we could not separate "late" from "old".

**Can we say that length causes a fall or a rise?**
No. In a walk without repeats, choice number, visited places and text length grow together.

**Why does each name need to be one token?**
We compare the probability of two answers. If one answer has two pieces, the comparison is not fair.

## About the statistics

**Why resample maps and not prompts?**
Prompts from one map are related. Treating them as separate makes the interval too small. [Miller](../research/5_warning_and_statistics.md#miller) shows how much it can matter.

**Why is "no significant difference" not the same as "same"?**
With little data you never find a difference. To claim "same" you must show that the difference is inside a limit, here 0.05.

**What does "error level 5%" mean?**
If there is no effect at all, our rule should say "yes" in at most 5 of 100 such studies. Step 06 tests this with made-up data, because real rules with many parts can behave differently.

**May I look at the results in the middle?**
Not at sealed ones. If you look and then change a rule, the p-value means nothing.

## About the models

**Why not GPT, Claude or Gemini?**
We need to see and change the inside. Closed models do not allow it.

**Why not the newest and biggest open models?**
The limit is 59.8 GPU-hours, and we must open every layer.

**What happened to the warning test, the security test and Olmo?**
They are good ideas for a later paper. One clear question with one clear answer is stronger than three half answers. See [kept for later](../later/README.md).

## About work here

**I have no GPU. Can I help?**
Yes. All code in this repo runs on a CPU. Steps 01 to 06 need only a laptop. See [the work in order](../../TICKETS.md).

**I am new to git.**
Follow [`ONBOARDING.md`](../ONBOARDING.md) line by line. Your first change is one line in a table.

**Can I use AI tools?**
Yes, and say so in the pull request. ICML asks us to disclose real AI use. You must understand and check everything you submit. An AI must never invent a citation or a number.

**Can I talk about this project outside?**
Not with the repo link, and not as "an ICML submission". Review is anonymous. Ask Hemu first.

**Can we be sure that it gets published?**
No. Nobody can promise that. We aim for an honest and complete paper.
