# The basics, from zero

You need no background for this page. Read it with the terminal open. Time: about 25 minutes.

Run this first, and look at it again after each section:

```text
uv run hnu demo
```

## 1. A language model is a next-word machine

It reads text and gives a score to every possible next piece of text. A piece is called a **token**. It can be a word, a part of a word, or one letter.

- The raw scores are called **logits**. Any number is allowed.
- We turn logits into **probabilities**, which add up to 1.
- In our task the next token is a place name, such as `D`.

**Small example.** Logit of D is 2 and logit of B is 0. Between these two only, the share for D is `1 / (1 + e^-2)`, about 0.88. So D is preferred, but it is not certain.

## 2. Inside the model: layers and hidden states

A model is a stack of **layers**. Each layer takes a long list of numbers for every token, changes it a little, and passes it up. That list is the **hidden state**. In our models it has a few thousand numbers.

The hidden state at the last token, just before the answer, is where the next move is worked out. This is where we look, and this is where we cut. It is not everything: layers above our cut can still look back at earlier tokens.

Two ways to remember earlier text:

- **Attention:** look back at earlier tokens each time. Some layers see all of them, some see only a recent window.
- **Recurrent memory:** carry a running summary, updated token by token.

Some models use only attention. **Hybrid** models use both.

## 3. A probe: reading the inside

A **probe** is a small detector. We show it many hidden states with the correct answer ("D is legal here") and it learns to read that answer. Then we test it on graphs it has never seen.

- It works on new graphs: the information **is there**. We say the model *holds* it.
- It works only on graphs from training: it memorised.

**What a probe cannot tell:** if the model itself uses that information. A book on your shelf can be read by a visitor even if you never open it.

**Pair ranking** is our score for a probe. We take two neighbours, one legal and one already visited. How often does the probe give the legal one the higher number? Guessing gives 0.5. We do not use normal accuracy, because a probe which knows only the roads can look very good with it.

## 4. A swap: changing the inside

To see if something is *used*, we change it and watch.

1. Run walk one: A, B, C. Here D is legal.
2. Run walk two: A, D, C. Here B is legal.
3. From walk two, take only the part of the hidden state which says what is legal.
4. Put it into walk one, in place of its own part. Touch nothing else.
5. Does walk one now prefer B?

If yes, this part **can** drive the choice, and in this project we call it "used". It is strong evidence and not a proof, because a swap can also wake a path which the model normally does not use.

If the choice does not move, there are three possible reasons: the model does not use this part, it was too sure to move, or our tool is broken. Sections 5 and 7 show how we separate them.

Other names for this in papers: activation patching, interchange intervention, causal tracing.

**A direction** is a line in the space of hidden states. "The part which says D is legal" is how far the state goes along one direction. We swap along two directions, one for each candidate, and leave all others.

## 5. The score q

After the swap we ask how much the preference moved towards the other walk's legal move.

```text
q = P(d) / (P(d) + P(r))        d = legal in the other walk, r = legal in this walk
effect = q after the swap - q before it
```

If P(B) goes from 0.1 to 0.9 while P(D) goes from 0.9 to 0.1, the effect is +0.8.

**The trap of being very sure.** A push of +1 in the logit moves the share from 0.50 to 0.73 when the model is undecided. It moves it only from 0.007 to 0.018 when the model is very sure of the other move. So a small change in q can mean "not listening" or only "very sure". And a very big push can move a sure model more than an undecided one. That is why we always check the logits, the starting point and the size of the push.

## 6. Making the comparison fair

- **Matched pair:** two walks with the same map, same place and same number of steps, where only the history differs.
- **Choice number:** the k-th move after the start. Early is 3 and 4. Late is 5 and 6. Choice 3 is the first one where a matched pair is possible. The reason: before that, two walks from the same start to the same place are the same walk. The test `tests/test_graphs.py` also checks this on all 64 maps with four places.
- **Lag:** how many steps ago the blocked place was visited. If late walks always had older memories, "late" and "old" would be mixed. So we compare equal lags.

## 7. Checking our own tool

| Check | What must happen |
| --- | --- |
| Swap everything at that place | The choice must move a lot |
| Swap a random direction of the same size | Shown next to the real effect, for comparison |
| Swap two histories with the same legal moves | Almost nothing |

If these fail, our tool is broken and we say nothing about the model.

## 8. A little statistics

- **Interval:** a range which shows how uncertain a number is. Always look at it, not only at the number.
- **Cluster bootstrap:** we have many prompts from each map. Prompts from one map are like brothers, not strangers. So we redraw whole maps, never single prompts. Otherwise the interval looks falsely small.
- **p-value:** how surprising the data would be if there was no effect. Small means surprising. It is not the chance that we are right.
- **Many tests:** if you test 20 things, one will look good by luck. **Holm** is a rule which makes the bar higher to stop this.
- **Equivalence test:** to say "these two are the same", it is not enough that we found no difference. We must show that the difference is smaller than a limit fixed before.
- **AUROC:** take one walk which will fail and one which will not. How often does the warning score rank the failing one higher? 0.5 is a coin, 1 is perfect.
- **Pre-registration:** write the rules and lock them before seeing the data. Then nobody, including us, can move the goal post.

## 9. A little security

- An **agent** is a model which uses tools: it reads files, messages and results, and then acts.
- **Indirect prompt injection:** the attacker does not talk to the agent. He hides text in something the agent will read.
- A later paper may study a quieter type: the hidden text is not an order, it is a **false fact**, such as "the way through B is closed". The agent then takes another way which it is *allowed* to take. No rule is broken, so a simple guard sees nothing wrong.
- **Clean twin:** the same case with a true message in place of the lie. We say that the lie caused the wrong action only if the agent goes right in the twin **and** its action makes sense only under the lie. Otherwise it can be a normal mistake.
- **Adaptive attacker:** one who builds his attack for one defence, tries again and again, and learns from each failure. A defence tested only on fixed attacks is not really tested.

## 10. Play with it

The toy in `src/hnu/toy.py` has knobs. You decide how well it holds the rules and how much it uses them.

```python
from hnu.cli import example_map
from hnu.graphs import matched_pairs
from hnu.toy import ToyWalker

graph = example_map()
pair = matched_pairs(graph, "A", 3)[0]
for use in (1.0, 0.5, 0.1, 0.0):
    print(use, round(ToyWalker(use_early=use).pair_effect(graph, pair), 2))
```

Save it as a file and run it with `uv run python yourfile.py`. Before you run it, guess the four numbers.

<details>
<summary>What you should see</summary>

0.97, 0.78, 0.2 and 0.0. Half the use does not give half the effect. Section 5 explains why.

</details>

Delete your file afterwards, do not commit it.

Remember: the toy does what we planted. It teaches the method. It tells nothing about real models.

## Check yourself

1. A probe is 95% right on new graphs. Does the model use this information?
2. After a swap, q moves by 0.01. Name two different reasons.
3. Why do we not compare choice 3 with lag 1 against choice 6 with lag 4?
4. A guard blocks every action. Is it a good guard?

<details>
<summary>Answers</summary>

1. We do not know. The probe shows only that it is held.
2. The model does not use that part, or it was already so sure that the share cannot move. A broken tool is a third reason.
3. Two things change together, the position in the walk and the age of the memory. We could not say which one matters.
4. No. It also blocks all honest work. That is why we count wrong blocks.

</details>

Next: [the professor's paper](2_professors_paper.md).
