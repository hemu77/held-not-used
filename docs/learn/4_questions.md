# Questions people ask

Search here first (Ctrl+F). If your question is missing, open an issue with the "Question or idea" form. When it is answered, add it here. Then the next person will not be stuck.

## About the idea

**Is this not already known?**
"Models know but do not act" is known. See [Luo et al.](../research/1_held_or_used.md#luo) and [Okcu et al.](../research/1_held_or_used.md#okcu). What we did not find is one study which follows the swap effect along one walk, on matched pairs with equal lag, and tests the wrong-map story on the same graphs.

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
We publish it at the same size. The plan has a sentence ready for each result. See [the table](3_our_plan.md#what-each-result-would-mean).

## About the method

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
Yes, and this is one of the most serious open points (D-020). We read just before the move, and the next name may already be forming there. A model which mostly chooses legal moves then makes any probe look good. So we need a comparison with the model's own next-token scores, and the accuracy on steps where the model prefers an *illegal* move.

**What is "lag" and why does it matter?**
How many steps ago the blocked place was visited. If late choices always had older memories, we could not separate "late" from "old".

**Can we say that length causes the fall?**
No. In a walk without repeats, choice number, visited places and text length grow together.

**Why does each name need to be one token?**
We compare the probability of two answers. If one answer has two pieces, the comparison is not fair.

## About the statistics

**Why resample maps and not prompts?**
Prompts from one map are related. Treating them as separate makes the interval too small. [Miller](../research/5_warning_and_statistics.md#miller) shows how much it can matter.

**Why is "no significant difference" not the same as "same"?**
With little data you never find a difference. To claim "same" you must show that the difference is inside a limit, here 0.05.

**Why 0.05/3?**
We have three main claims. Each gets one third of the 5% error.

**Where does 408 come from?**
If the true wrong-block rate were 1%, the chance of zero blocks in 408 tasks is 0.99^408, about 1.66%. That is just under 1/60, which is 0.05/3, our level for one main claim. If even one of the 408 is blocked, we cannot claim 1%. Test: `tests/test_stats.py`.

**May I look at the results in the middle?**
Not at sealed ones. If you look and then change a rule, the p-value means nothing.

## About security

**Is it a real attack if every action was allowed?**
Yes. The user wanted one thing and the attacker made another thing happen. Policies check permission, not truth.

**Why not only check the host's records?**
Often that is the best guard, and it is guard 7 in our test. But records can be missing or old. Our reading must show its value there. If it adds nothing, we say so.

**May I put attack texts in git?**
Simple lies for our toy world, written by hand, such as "the way through B is closed", are fine. Texts found by an attacker program are not. They stay in `attacks/raw/`, which git ignores, and optimised strings are never published.

**Can I test on a live product?**
No. Only on our own models in our own setup.

## About the models

**Why not GPT, Claude or Gemini?**
We need to see and change the inside. Closed models do not allow it.

**Why not the newest and biggest open models?**
More than a million short runs are needed. See section 9 of the plan.

**Is Granite a hybrid?**
No. Granite 4.2 8B is dense in our plan. Do not mix it with papers about Granite 4.0 hybrids.

**Are the two Olmo models twins except for recurrence?**
No. Width, data mix and learning-rate schedule also differ. Some papers call them matched. [The model's own report](../research/4_state_and_hybrids.md#merrill_olmo) says otherwise.

## About work here

**I have no GPU. Can I help?**
Yes. All code in this repo runs on a CPU. See [how to help without a GPU](../../README.md#how-to-help-without-a-gpu).

**I am new to git.**
Follow [`ONBOARDING.md`](../ONBOARDING.md) line by line. Your first change is one line in a table.

**Can I use AI tools?**
Yes, and say so in the pull request. ICML asks us to disclose real AI use. You must understand and check everything you submit. An AI must never invent a citation or a number.

**Can I talk about this project outside?**
Not with the repo link, and not as "an ICML submission". Review is anonymous. Ask Hemu first.

**Can we be sure that it gets published?**
No. Nobody can promise that. We can promise an honest and complete paper.
