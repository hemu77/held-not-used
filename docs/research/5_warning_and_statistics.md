# 5. Warning scores and honest statistics

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

> The warning test and the security test are [kept for a later paper](../later/README.md). For the core paper, read here the parts about statistics.

## What this area is about

A teacher says, "This boy will fail." Did she see him go wrong in today's exam, or does she only know that the paper is hard? Both guesses can be right. Only the first helps this boy today.

Language models have the same problem. A **warning score** is a number computed before a mistake, which should be higher when a mistake is coming. It can come from text, from uncertainty (how unsure the model is), or from a **probe**, a small detector which reads the model's hidden activity.

Most papers report **AUROC**. Take one bad case and one good case at random. AUROC is the chance that the bad one has the higher score. A tie counts as half. 0.5 is guessing and 1.0 is perfect.

## The story so far

First, people asked if models know when they are right. Large models gave sensible probabilities when the question format was right, but struggled on new tasks [Kadavath et al. (2022)](#kadavath2022know). Later, probes predicted a correct answer before any word was written [Moreno Cencerrado et al. (2025)](#cencerrado2025noanswer).

Then the work moved to agents, which act in many steps. Probes predicted final failure from the first rounds [Ruan et al. (2026)](#ruan) and within the first three steps [Sherawat et al. (2026)](#sherawat). But in one model of the second paper, the live alarm was no better than always saying "fail": precision was 0.656 when 0.650 of the runs failed.

In September and October 2026 came the doubt. A score which only knows how often the other runs of a task failed reached AUROC 0.945 over all tasks, and even more in two other data sets. Between runs of the same task it was at chance [EsfandyariDoulabi et al. (2026)](#esfandyari). Such a score needs earlier runs. A score from only the task text and the code repository reached 0.598. A second paper found the same pattern in math reasoning [Bulut (2026)](#bulut2026path). A third showed that hidden states often add little when the opponent is strong [Li et al. (2026)](#li2026incremental).

So today we know that failure can be predicted across tasks. Whether early signals see *this run* going wrong is much less sure.

## How a warning score can fool you

1. **It reads the map, not the walk.** Hard maps give more mistakes [EsfandyariDoulabi et al. (2026)](#esfandyari), [Bulut (2026)](#bulut2026path). *Test 2:* the baseline sees the graph, which helps, but the main result pools all maps. A within-graph AUROC and a map-only baseline are proposed (decision D-005), not yet accepted. The within-graph AUROC matters more, because a map-only baseline can miss much of the real difficulty.
2. **The opponent is weak.** With a strong baseline, hidden states added 0.0016 and 0.0040 AUROC on open answers, and 0.0289 and 0.0596 on multiple choice, for two models. When the baseline also saw the full answer text, 0.0596 fell to 0.0387 [Li et al. (2026)](#li2026incremental). *Test 2:* we freeze a combined baseline first, and need a gain of at least 0.05.
3. **It works only at the end.** On deep research tasks, uncertainty reached a mean AUROC of 0.85 at the finish, but no signal had a mean above 0.60 at half way. On a command-line benchmark it was better, 0.655 to 0.781 at half way [Li et al. (2026)](#li_last). *Test 2:* the prediction is frozen before choice t, and the target is the first illegal move at t+1.
4. **It repeats the model's own opinion.** Correctness probes can follow what the model believes, not what is true [Lu (2026)](#lu2026selfjudge). *Test 2:* labels come from the graph, and uncertainty is in the baseline. This reduces the problem but does not remove it.
5. **It breaks on a new model.** One monitor fell to 0.527 without recalibration, against 0.885 with it [Dubey (2026)](#dubey). *Test 2:* Granite's outcomes stay sealed and are opened once. Granite's probe still gets graph labels, and we say so.
6. **It is called a cause.** Probes read errors well, but patching did not repair them [Yuan et al. (2026)](#yuan2026hidden), [Sherawat et al. (2026)](#sherawat). In the second paper it improved 0 of 9 and 0 of 12 pairs, in one model. *Test 2:* the score is checked against real swaps. If it fails there, we call it only a predictor.
7. **It counts one map many times.** Error bars which ignore groups were up to about 3 times too small in one real test [Miller (2024)](#miller). *Test 2:* we resample whole graphs, with both methods on the same walks.
8. **There are too few failures.** Small studies miss real effects and exaggerate others [Card et al. (2020)](#card2020power), and usual error bars are poor on small sets [Bowyer et al. (2025)](#bowyer2025clt). *Test 2:* at least 150 first-error walks in each test set, and a power simulation before registration.
9. **We try until something works.** Many comparisons without correction mislead [Dror et al. (2017)](#dror2017replicability). *Test 2:* rules are filed first [van Miltenburg et al. (2021)](#miltenburg2021prereg), and each main claim gets one third of the 5% error level.
10. **A good score is sold as safety.** A critic with AUROC 0.94 cut one model's success by about 26 points when it stepped in [Vasudev et al. (2026)](#vasudev2026paradox). *Test 2:* we only predict. We do not claim to prevent errors.

## Where people disagree

**Does the signal survive when difficulty is removed?** One paper says yes, after splitting tasks into easy, medium and hard. In the one model shown, AUROC was 0.72, 0.60 and 0.59 [Sherawat et al. (2026)](#sherawat). Two say that early signals are near chance within a task [EsfandyariDoulabi et al. (2026)](#esfandyari), [Bulut (2026)](#bulut2026path). Another found a within-problem difference, but with only 13 to 24 usable problems per model [Yuan et al. (2026)](#yuan2026hidden). The checks are different, so these results are not a clean contradiction.

**Do hidden states add anything?** One paper found more signal inside than in behaviour [Ruan et al. (2026)](#ruan). Against a stronger output baseline the gain was very small on open answers and larger on multiple choice, 0.0289 and 0.0596 [Li et al. (2026)](#li2026incremental). When a probe disagreed with the model's answer, the gain over model confidence was 0.079 [Ravulapalli et al. (2026)](#ravulapalli2026legible).

**Does a monitor transfer?** One fell close to chance level without recalibration [Dubey (2026)](#dubey). A text-only monitor kept most of its strength on a new family, after its threshold was set on validation data [Wang et al. (2026)](#wang2026failfast).

## What is still open, and which part our paper takes

Still open: can a reading of the *rule state*, not general failure, warn one step ahead, beyond a strong baseline, on a family whose outcomes nobody has seen?

We take only this narrow part, as one piece of the combination in CONTEXT.md. We do not claim to be first at early failure prediction, hidden-state warning or transfer.

## The hardest questions a reviewer can ask us

**"Is your gain only map difficulty?"** The baseline sees the graph, so part of this is covered. The registered rule does not fully answer it. The within-graph score would, and D-005 should be accepted before the freeze.

**"Why should you get 0.05 when others mostly got less?"** In [Li et al. (2026)](#li2026incremental) only one of four main gains passed 0.05. It was 0.0596, and it fell to 0.0387 when the baseline saw the full answer text. We have no result yet. Our score uses an exact rule state, which question-answering work does not have. This is a hope, not evidence. If the gain is smaller, H2 fails and we report it.

**"If the gain is not significant, does the score add nothing?"** No. That needs an equivalence test, which checks that an effect is smaller than a limit fixed earlier [Lakens et al. (2018)](#lakens2018tost). H2 has no such test, so we would report the interval only.

**"Is Granite really unseen?"** Its outcomes are. Its graph labels are used to train its probe. We call it outcome-blind transfer, not zero-shot.

**"You have the graph, so why not just check each move?"** In our task, checking is better. The test measures what the model's inside tells us. It is not a product.

**"Are 150 failures enough?"** We do not know. Only the power simulation on development data can tell, and it is not done.

## Read in this order

1. [EsfandyariDoulabi et al. (2026)](#esfandyari): the main trap, with the clearest numbers.
2. [Sherawat et al. (2026)](#sherawat): the nearest work to Test 2, and the other side of the debate.
3. [Li et al. (2026)](#li2026incremental): how to test added value fairly.
4. [Miller (2024)](#miller): groups, pairs and sample size in simple formulas.
5. [Dubey (2026)](#dubey): why a new model can break a monitor.
6. [Vasudev et al. (2026)](#vasudev2026paradox): why prediction is not prevention.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="esfandyari"></a>

#### Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction

EsfandyariDoulabi et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.05572) · [Consensus](https://consensus.app/papers/details/w:34d1a809-2a77-4577-a10f-36f8634af901/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `esfandyari`

- **Question:** Do failure predictors see that this run is going wrong, or only that the task is hard?
- **What they did:** They used benchmarks where the same agent tries the same task many times. They separated comparisons between different tasks from comparisons between good and bad runs of one task.
- **What they found:** In two of the data sets, more than 99.93% of the pairs behind the usual pooled AUROC compare different units (one unit is one model on one task). A score made from the results of the other runs of the same unit reached a pooled AUROC of 0.945 in one data set, 0.974 in a second and a median of 0.985 in a third. Inside a unit it is 0.500 by design. A score made before the run from only the task text and the code repository reached 0.598 in the first data set. Early monitors stayed near chance within a task (about 0.45 to 0.54 in the first five steps). Early hidden-state probes were weak too, with means of 0.509 and 0.513.
- **For our paper:** This is the biggest danger to Test 2. Our registered H2 is a pooled gain, so alone it cannot rule out map difficulty. We need several walks on each graph, a within-graph AUROC and a map-only baseline. A map-only baseline may be much weaker than the true difficulty, as 0.598 against 0.945 shows here, so beating it is not enough. Decision D-005 proposes this, but it is not accepted yet.
- **Careful:** The 0.945 score uses the results of other runs, so nobody can have it before a new task is tried. The weak result is mostly for early steps. In some data sets within-task prediction improves later in a run and is stronger for weaker agents, but in one large data set it stayed at chance up to twenty turns.

<a id="li2026incremental"></a>

#### Detecting Errors in Large Language Model Responses: The Incremental Predictive Value of Hidden States

Li et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.27455) · [Consensus](https://consensus.app/papers/details/w:18ad33de-ab7e-4566-a626-541c7d156c05/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `li2026incremental`

- **Question:** How much do hidden states add when the output-side baseline is already strong?
- **What they did:** They built one combined baseline from everything visible at the output. Then they measured detection before and after adding hidden states, with the same splits and rules.
- **What they found:** In the main test, adding hidden states raised AUROC by 0.0016 (Qwen) and 0.0040 (Llama) on open-ended generation, and by 0.0289 (Qwen) and 0.0596 (Llama) on multiple choice. When the Llama baseline also saw the full answer text, not only the chosen option, its gain fell from 0.0596 to 0.0387 (95% interval 0.0264 to 0.0515).
- **For our paper:** This is a direct danger to H2. Our rule needs a gain of at least 0.05. Only one of the four main gains passed it, and it fell below 0.05 when the baseline got more text. So our baseline must see everything that is visible in the output. The design is also the right model for our own comparison.
- **Careful:** It is about wrong answers to questions, not walks with state. Small gains there do not decide our result, but they tell us to expect a hard test.

<a id="sherawat"></a>

#### Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making

Sherawat et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.09388) · [Consensus](https://consensus.app/papers/details/w:dff6f2b1-7675-4bf3-b9aa-52382e7ad37b/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `sherawat`

- **Question:** Does an agent's hidden activity show how the whole run will end?
- **What they did:** They probed five models from two families on WebShop and ALFWorld runs. They checked other explanations such as prompt length and task difficulty. Then, in one model (Qwen2.5-72B) on WebShop, they patched hidden states from good runs into failing runs.
- **What they found:** A simple probe that scores the whole run reached AUROC from 0.577 to 0.851 over ten model and environment pairs. In one model the signal stayed when tasks were split into easy, medium and hard groups (0.72, 0.60 and 0.59). As a live alarm it nearly always fired within the first three steps, but in Qwen2.5-72B its precision was 0.656 when 0.650 of all runs failed, so it was no better than always saying "fail". Patching improved the final reward in 0 of 9 pairs with a broad patch and 0 of 12 pairs with a single-layer patch.
- **For our paper:** This is the nearest work to Test 2. We cannot claim to be first to read failure early. Our difference is the target (the first illegal move, one full choice ahead), the gain over a strong baseline, and one sealed test on a new family.
- **Careful:** The check with easy, medium and hard groups is weaker than comparing good and bad runs of the very same task, which the paper does not report. The patching test is small and covers one model in one environment.

<a id="miller"></a>

#### Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations

Miller (2024, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2411.00640) · [Consensus](https://consensus.app/papers/details/w:0925419a-4ec7-4a7f-a76f-4b66dcc81d44/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read the full text · BibTeX key `miller`

- **Question:** How should we put honest error bars on language model tests?
- **What they did:** The author treats test questions as a sample from a larger set. He gives formulas for grouped questions, for comparing two models on the same questions, and for planning the sample size.
- **What they found:** When questions come in groups, the correct standard error was up to about 3 times larger than the simple one on a real test (1.34 against 0.44 on DROP). Comparing two models question by question reduces noise when their scores move together.
- **For our paper:** This is our method base. Many steps and walks share one graph, so the graph is the unit we resample, and gains are paired on the same walks.
- **Careful:** The formulas are for average scores. An AUROC is not a simple average, so we use a bootstrap over whole graphs instead.

### Core papers

<a id="bulut2026path"></a>

#### It's the Problem, Not the Path: Budget and Difficulty Confounds in LLM Reasoning Trajectories

Bulut (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.03436) · [Consensus](https://consensus.app/papers/details/w:7c5ccf25-b556-4af9-be27-6d837d95bc97/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `bulut2026path`

- **Question:** Do early hidden signals tell about this attempt, or only about the problem?
- **What they did:** The author ran a pre-registered test with a difficulty baseline, and also rebuilt a published early-prediction result on public data.
- **What they found:** A score which never sees the reasoning reached AUROC 0.873 on 192,000 generations. The rebuilt early probe had a pooled score of 0.849, measured with eight samples per problem. Within one problem, measured with all 256 samples for each of 22 problems, it was no better than chance at all ten points checked (for example 0.496 at the point t=4). The registered test found no detectable outcome signal beyond problem difficulty.
- **For our paper:** A second and separate warning about the same trap as EsfandyariDoulabi et al. It says that a question-only baseline or a within-problem test is required. For us this means a map-only baseline or a within-graph score.
- **Careful:** The 0.849 and the 0.496 come from two different sample sets, so they are not one direct before-and-after comparison. The paper does not prove that no within-attempt signal exists anywhere. A later check in the same paper found a small leftover signal, mostly in three problems.

<a id="dubey"></a>

#### Real-Time Detection and Repair of LLM Agent Failures

Dubey (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.02464) · [Consensus](https://consensus.app/papers/details/w:dc86f3f1-b62c-4892-80f2-90452ed5fc8b/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `dubey`

- **Question:** How well can cheap monitors catch a failing agent while it runs?
- **What they did:** The author trained monitors only on healthy runs, using step data such as text embeddings and token uncertainty. They were tested on 2,823 agent episodes, and flagged runs were rolled back and run again.
- **What they found:** The main monitor caught 0.71 of failures at a 5% false-alarm budget. Moved to a new deployment without recalibration, AUROC was 0.527, against 0.885 after recalibration. A fixed rule that recomputes totals from tool results caught 60% of failures with 0 of 63 false alarms.
- **For our paper:** This is a danger for the Granite part of Test 2, because we do not use Granite's outcomes for tuning. It also shows that a simple exact check can beat a learned monitor.
- **Careful:** Not every transfer failed. The same abstract reports ranking scores of 0.745 and 0.779 on two outside data sets with no retraining.

<a id="li_last"></a>

#### Last Step Matters: Early Uncertainty Cannot Predict Failure in Long-Horizon Agents

Li et al. (2026, EMNLP, published). [Paper](https://arxiv.org/abs/2608.29685) · [Consensus](https://consensus.app/papers/details/w:8b0e3680-32e6-40fc-8bc3-52b5f67204b3/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `li_last`

- **Question:** Can a model's own uncertainty in the middle of a long task predict failure?
- **What they did:** They tested stated confidence, perplexity and other uncertainty signals at each stage of long research tasks. They averaged the scores over 15 model and benchmark pairs.
- **What they found:** Stated confidence at the end gave a mean AUROC of 0.85. At half of the run, no signal had a mean AUROC above 0.60, and mixing five signals did not beat stated confidence alone. Agents often leave one search path for another, so early signals lose their link with the end.
- **For our paper:** It supports two choices in Test 2: predict only one choice ahead, not the final result, and keep plain uncertainty inside the baseline.
- **Careful:** The 0.60 is a mean over 15 pairs on deep research tasks, not a limit for each pair. When the authors kept the lowest confidence seen so far, the mean at half way was 0.62. The result also depends on the task. On TerminalBench, a command-line benchmark, confidence at half of the run gave AUROC from 0.655 to 0.781. A walk also builds on earlier moves, so our uncertainty baseline may be strong.

<a id="lu2026selfjudge"></a>

#### Diagnosing Correctness Probes under Self-Judgement Confounding

Lu (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2607.16799) · [Consensus](https://consensus.app/papers/details/w:f4212644-cddd-4197-ba14-724f1eed84b2/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `lu2026selfjudge`

- **Question:** Does a correctness probe read the truth, or what the model believes about itself?
- **What they did:** The author collected cases where the true answer and the model's own judgement disagree, and checked which one the probe follows. Four models up to 14 billion parameters were used.
- **What they found:** In high-confidence disagreements, usual correctness probes often followed the model's own judgement. The self-judgement direction moved across tasks above chance in every model, but the true-correctness direction did not.
- **For our paper:** A probe that transfers well to Granite may only carry confidence. Our labels come from the graph, and uncertainty is in the baseline, but we should also look at confident wrong moves separately.
- **Careful:** These are question-answer tasks in chosen conflict cases. It does not say that every probe has this problem on every input.

<a id="rahman2026traverse"></a>

#### Locating Hidden Failures Makes Long-Horizon Agents More Reliable

Rahman et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.17930) · [Consensus](https://consensus.app/papers/details/w:3f871519-1ded-4450-9813-534493138e2b/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `rahman2026traverse`

- **Question:** Where do long agent runs first go wrong, and can we find that place?
- **What they did:** They studied 2,518 agent runs in software, computer use and science, and sorted 6,967 mistakes into 78 types. They also trained a 4B model to locate failures.
- **What they found:** After the first mistake an agent often did not recover and rarely noticed it. Even the best of six large judge models found the first mistake in fewer than a third of runs. The small trained model did far better.
- **For our paper:** It supports our endpoint, the first error. In our maps the first illegal move is known exactly from the graph, so we do not need a judge for this label.
- **Careful:** It finds mistakes after they happen. We try to warn before, which is a different task.

<a id="ravulapalli2026legible"></a>

#### Legible Failures: Detecting and Repairing In-Context Binding Errors

Ravulapalli et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.11216) · [Consensus](https://consensus.app/papers/details/w:288a518a-155d-4640-8210-f1a0bb58da98/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `ravulapalli2026legible`

- **Question:** When a model gives a wrong answer, did it hold the right one inside?
- **What they did:** They used a task where the model must link names to duties given in the prompt. Over 16 public checkpoints they compared a probe's answer with the model's own answer.
- **What they found:** A score built from disagreement between probe and output improved failure detection over the model's own confidence by 0.079 AUROC (95% interval 0.036 to 0.126). The probe's raw confidence gave no measurable gain. Steering towards the probe's answer raised accuracy by 0.168 on average in eight models.
- **For our paper:** This is support and danger together. It shows that a gain above 0.05 is possible from a held-against-said signal. It also means that this idea is not new, so we claim only our step-by-step setting and stronger tests.
- **Careful:** The gain is over model confidence alone, which is weaker than our combined baseline. It detects a failure in the same answer, not one full choice ahead.

<a id="ruan"></a>

#### Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade

Ruan et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2607.06503) · [Consensus](https://consensus.app/papers/details/w:47fb396b-35f7-4a98-a13e-26d3ff6d4082/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `ruan`

- **Question:** Can we stop an agent early when its hidden activity says that the run will fail?
- **What they did:** They trained simple linear probes on the hidden state after each round, on TextCraft and WebShop with three small models. They then set stopping gates which keep a chosen share of the runs that would have succeeded.
- **What they found:** Probes predicted final failure from the first rounds, with AUC of 0.86 and 0.81 at round 1 for two TextCraft models. Adding behaviour features on top of the probe gave no further gain. At a target of keeping 90% of successful runs, the best setting on TextCraft saved 60.2% of generated tokens.
- **For our paper:** This is a baseline and a danger. A general hidden-state failure probe must be inside our strong baseline, because it may already contain what our warning score knows.
- **Careful:** The runs are split by task, which stops leakage, but we saw no within-task score in the parts we read. The authors also say that transfer without new labels was not tested.

<a id="srey2026transfer"></a>

#### From Signals to Transfer: A Factorised Study of Probe-Based Uncertainty Estimation in Large Language Models

Srey et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.27679) · [Consensus](https://consensus.app/papers/details/w:c31c8959-4c5e-4a37-afdb-34d2717053df/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `srey2026transfer`

- **Question:** Which choices make an uncertainty probe work, and which make it survive a change of data?
- **What they did:** They compared features, training data and test settings for probes under matched conditions.
- **What they found:** On the same kind of data, raw hidden states and attention features were hard to beat. When the data changed, structured and compressed features held up better. Prompt and label choices also changed the results a lot.
- **For our paper:** It supports using the same small set of relative-depth summaries for each family in the Granite predictor, not raw hidden vectors.
- **Careful:** Here the change is in the data. The abstract does not say that probes were moved from one model family to another.

<a id="vasudev2026paradox"></a>

#### Accurate Failure Prediction in Agents Does Not Imply Effective Failure Prevention

Vasudev et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2602.03338) · [Consensus](https://consensus.app/papers/details/w:d823fe23-f551-4a72-83c2-513e2ad4db93/?utm_source=claude_desktop) · Tests 2, 3 · We read parts of the text · BibTeX key `vasudev2026paradox`

- **Question:** If we can predict failure well, does stepping in help the agent?
- **What they did:** They trained a small critic model to predict failure, then let it interrupt agents on three benchmarks. They counted runs saved and good runs broken.
- **What they found:** The critic had an AUROC of 0.94, yet stepping in cut success by about 26 points for one model on HotPotQA. On a benchmark where most runs fail, the best significant gain was 2.8 points. In their matched comparison, nearly all the harm came from stepping in at the first two steps.
- **For our paper:** A limit for our text: a good warning is not a safer agent. We report prediction only, and we should not write that our score prevents errors.
- **Careful:** The full text carries a different title, The Intervention Paradox. The authors treat the small positive gain as directional evidence, not a precise number.

<a id="wang2026failfast"></a>

#### Fail-Fast, Restart-Smart: Early Failure Prediction and Restart for SWE Agentic Tasks

Wang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.03222) · [Consensus](https://consensus.app/papers/details/w:deee064d-c02d-492c-8ccd-90c210469028/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `wang2026failfast`

- **Question:** Can a small text-only monitor stop failing coding agents early, also for other models?
- **What they did:** They trained a 0.6B monitor on runs of one Qwen model, using visible text only. They tested it on three other agents, including one closed model, and compared with a control that only counts steps.
- **What they found:** At a 5% false-alarm target it caught 30.5% of failing runs on its own model and 27.2% on a Gemma model. It saved 14.6% to 20.4% of tokens over the four agents, more than the step-count control on the main model.
- **For our paper:** It is good news for transfer to a new family, and it is a strong idea for our baseline: text and length alone can carry much of the signal.
- **Careful:** The alarm threshold is calibrated on validation data, so it is not transfer with zero new information. It predicts failure of the full run, not the next step.

<a id="yuan2026hidden"></a>

#### Hidden Error Awareness in Chain-of-Thought Reasoning: The Signal Is Diagnostic, Not Causal

Yuan et al. (2026, ICML Workshop on Mechanistic Interpretability, published). [Paper](https://arxiv.org/abs/2605.09502) · [Consensus](https://consensus.app/papers/details/w:4417d725-100c-47af-992a-1ffbd17407ba/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `yuan2026hidden`

- **Question:** Do models notice their own reasoning errors inside, and can that signal repair them?
- **What they did:** They probed hidden states during step-by-step math reasoning and compared with stated confidence and text. Then they tried four ways to use the signal for repair.
- **What they found:** One model's probe reached 0.95 AUROC on full solutions and 0.79 from the first step. On problems with both good and bad attempts, wrong attempts got higher error scores. All four repair methods failed, so the authors call the signal a reading and not a cause.
- **For our paper:** It supports an early inner signal, and it gives a within-problem check which we can copy. It also warns us not to call our warning score a measure of use without a real edit.
- **Careful:** This is a workshop paper, not a main conference paper. Results differ between models: cross-validated AUROC was only 0.669 for the 7B Qwen model. The within-problem check had just 13 to 24 mixed problems per model, and the gap was small for the 14B model.

<a id="cencerrado2025noanswer"></a>

#### No Answer Needed: Predicting LLM Answer Accuracy from Question-Only Linear Probes

Moreno Cencerrado et al. (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2509.10625) · [Consensus](https://consensus.app/papers/details/w:1a012f9f-60ec-4691-8b9e-835150d7e02c/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `cencerrado2025noanswer`

- **Question:** Can we predict from the question alone whether the model will answer correctly?
- **What they did:** They took hidden activity after the question was read and before any answer was written. They trained linear probes on trivia questions in three model families, from 7B to 70B parameters.
- **What they found:** The probes predicted later success on trivia and on other knowledge data, and did better than black-box baselines and stated confidence. They became weak on questions that need mathematical reasoning.
- **For our paper:** It shows both sides. A signal exists before the answer, but a question-only signal is exactly what a map-only signal would be for us. So we need the map-only baseline.
- **Careful:** Predicting which questions will go wrong is not the same as seeing that one attempt is going wrong.

<a id="card2020power"></a>

#### With Little Power Comes Great Responsibility

Card et al. (2020, EMNLP, published). [Paper](https://doi.org/10.18653/v1/2020.emnlp-main.745) · [Consensus](https://consensus.app/papers/details/w:f739a591-ae33-48b0-8e3d-c3ef75b3c666/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read only the abstract · BibTeX key `card2020power`

- **Question:** Do language technology experiments have enough data to see the effects they claim?
- **What they did:** They studied statistical power, the chance to detect an effect which is really there, over a set of existing papers and data sets.
- **What they found:** Experiments with too little power were common. They make real gains hard to tell from noise and raise the chance of exaggerated findings. In translation, 2,000 test sentences gave about 75% power for a difference of 1 BLEU point.
- **For our paper:** It supports our power simulation before registration, and the rule that fewer than 150 first-error walks cannot support the claim.
- **Careful:** A result without significance in a small study does not prove that there is no effect.

<a id="lakens2018tost"></a>

#### Equivalence Testing for Psychological Research: A Tutorial

Lakens et al. (2018, Advances in Methods and Practices in Psychological Science, published). [Paper](https://doi.org/10.1177/2515245918770963) · [Consensus](https://consensus.app/papers/details/w:ada19435-8716-45b3-a4b9-69814105d10c/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `lakens2018tost`

- **Question:** How can we show that a difference is too small to matter?
- **What they did:** They explain equivalence testing with two one-sided tests. First you fix the smallest difference that matters, then you test whether the real one is smaller than that, on both sides.
- **What they found:** The method can reject effects as large as the chosen limit. The paper is a tutorial with worked examples and ways to choose that limit.
- **For our paper:** H1 uses this to show that readability stays within 0.05 early and late. In Test 2, if the gain is not significant, we cannot say the score adds nothing unless a similar test or interval shows it.
- **Careful:** The limit must be chosen for a reason and before seeing the result. Our 0.05 needs one clear sentence of reason in the paper.

### Go deeper

<a id="garg2026floor"></a>

#### How High Is 0.6? Floors, Ceilings, and Headroom in Interpretability Probing

Garg (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.08544) · [Consensus](https://consensus.app/papers/details/w:c29b15f0-8807-4487-a0a8-2ed6e3eccf0b/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `garg2026floor`

- **Question:** What does a probe score of 0.6 really mean?
- **What they did:** The author reads every probe score between two marks: a floor, which simple inputs already give, and a ceiling, which the full input can give. Four known probing studies were checked again.
- **What they found:** Against a floor made from the input text alone, some of the four claims held, while others were largely explained by the text.
- **For our paper:** It gives a clean way to report Test 2: map-only and text-only scores are the floor, and only the part above it counts for us.
- **Careful:** It is about whether a probe shows inner computation, not about failure warnings. We borrow only the way of reporting.

<a id="goel2026knowing"></a>

#### The Knowing-Saying Gap: When Probes See Errors that Confidence Misses

Goel et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.07528) · [Consensus](https://consensus.app/papers/details/w:bc21182b-1176-499f-ae72-b7706445d3f8/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `goel2026knowing`

- **Question:** If a probe sees that the context is corrupted, can it also predict a wrong final answer?
- **What they did:** They placed errors in chains of arithmetic steps, and tested whether probes that see the corruption also predict the final result. One guess was registered before the test.
- **What they found:** Probes found corrupted context almost perfectly, but told nothing about whether the final answer was correct. The registered guess, that a lasting signal beats a peak signal, was refuted.
- **For our paper:** This is a danger for the link between Test 1 and Test 2. A clear reading of legality can exist and still give no warning of the next mistake.
- **Careful:** It is arithmetic with planted errors. In our walks the errors are the model's own.

<a id="hong2026clustered"></a>

#### Beyond Point Estimates: Reliable Evaluation of Prediction Performance Metrics under Clustered Data

Hong et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.03656) · [Consensus](https://consensus.app/papers/details/w:33b1d3d1-bb12-4c62-97ce-5db65f0ff209/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read only the abstract · BibTeX key `hong2026clustered`

- **Question:** How do we get honest error bars for prediction scores when the data comes in groups?
- **What they did:** They built one method for scores that come from a confusion table (counts of right and wrong predictions), such as accuracy and F1, with grouped data. They tested it in simulations.
- **What they found:** Their intervals covered the true value at close to the promised rate. Simple methods which ignore the groups gave too little uncertainty.
- **For our paper:** It supports resampling whole graphs. It also fits scores with a threshold, such as precision and recall at one alarm level.
- **Careful:** AUROC does not come from one confusion table, and the abstract does not name it. So we should not cite this paper as proof for our AUROC interval.

<a id="kotawala2026resolution"></a>

#### Resolution Diagnostics for Paired LLM Evaluation

Kotawala (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.30315) · [Consensus](https://consensus.app/papers/details/w:e7b9322b-4b6b-4437-8e1a-af3f012ae5f4/?utm_source=claude_desktop) · Tests 2, 3 · We read parts of the text · BibTeX key `kotawala2026resolution`

- **Question:** Are test sets large enough to say that one model beats another?
- **What they did:** The author computed the sample size needed for a paired test on two public leaderboards and compared it with the real size.
- **What they found:** On one leaderboard, 11 of 40 model pairs could not be separated at the usual 5% error level and 80% power. On the other it was 4 of 9 neighbouring pairs, and 6 of 9 when questions were grouped by subject.
- **For our paper:** Plan the size for the paired and grouped design we really use. A short formula for independent groups can be wrong by about a factor of two when results are close.
- **Careful:** It treats right or wrong answers, not AUROC gains. For H2 we need our own simulation.

<a id="kumaran2026errors"></a>

#### How LLMs Detect and Correct Their Own Errors: The Role of Internal Confidence Signals

Kumaran et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.22271) · [Consensus](https://consensus.app/papers/details/w:ba4e6198-616a-4941-81ff-5ac9a2f0e34c/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `kumaran2026errors`

- **Question:** How does a model notice that its own answer is wrong?
- **What they did:** They read the hidden state just after the answer and asked if it predicts error detection and later correction. They tested Gemma 3 27B and Qwen 2.5 7B on two tasks.
- **What they found:** This inner signal predicted error detection beyond the model's stated confidence, and stated confidence itself did far better than token probabilities. It also predicted which errors the model could correct.
- **For our paper:** It supports the hope that hidden activity adds something beyond token probability. It is one reason to try a general hidden-state predictor in our baseline.
- **Careful:** The signal is read after the answer is written. Our warning must come before the wrong move.

<a id="zhu2026guard"></a>

#### Dissecting Failure Dynamics in Large Language Model Reasoning

Zhu et al. (2026, ACL, published). [Paper](https://doi.org/10.18653/v1/2026.acl-long.401) · [Consensus](https://consensus.app/papers/details/w:d64dd6b8-27ec-4b79-9c8a-0a0090017f3f/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `zhu2026guard`

- **Question:** At which point does a chain of reasoning go wrong?
- **What they did:** They studied where errors begin in reasoning texts written by models. They then built a method which steps in at uncertain turning points.
- **What they found:** Errors often began at a few early turning points, and the text after that stayed locally sensible but wrong overall. These points came with short jumps in token-level uncertainty. Other continuations from the same point could still reach the right answer.
- **For our paper:** It says that next-token uncertainty can rise exactly where the error starts. So this baseline may be hard to beat in Test 2, and it must be computed at every choice.
- **Careful:** The abstract gives no numbers for these patterns, so we cannot say how large they are.

<a id="bowyer2025clt"></a>

#### Position: Don't Use the CLT in LLM Evals With Fewer Than a Few Hundred Datapoints

Bowyer et al. (2025, ICML, published). [Paper](https://arxiv.org/abs/2503.01747) · [Consensus](https://consensus.app/papers/details/w:07bc5913-b8df-481f-ab67-30a52675e630/?utm_source=claude_desktop) · Tests 2, 3 · We read only the abstract · BibTeX key `bowyer2025clt`

- **Question:** Are the usual error bars safe for small language model tests?
- **What they did:** They compared the usual large-sample formula with other methods on small test sets.
- **What they found:** With small test sets the usual formula did very badly and mostly gave error bars that were too small. The title sets the danger line at fewer than a few hundred data points.
- **For our paper:** Our minimum of 150 first-error walks is in this danger zone. It is a reason to check the bootstrap by simulation, and to use exact binomial bounds for false blocks in Test 3.
- **Careful:** It is a position paper. It does not say that a bootstrap over graphs is automatically safe with few events.

<a id="ghasemabadi2025gnosis"></a>

#### Can LLMs Predict Their Own Failures? Self-Awareness via Internal Circuits

Ghasemabadi and Niu (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2512.20578) · [Consensus](https://consensus.app/papers/details/w:bb6a1cd6-4e18-4593-b5c8-8cd13e9cd1ab/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `ghasemabadi2025gnosis`

- **Question:** Can a frozen model's inner activity show that its answer will be wrong?
- **What they did:** They built Gnosis, a small added network of about 5 million parameters. It reads hidden states and attention patterns and predicts whether the answer is correct.
- **What they found:** Over models from 1.7B to 20B parameters, it did better than strong inner baselines and large outside judges in accuracy and calibration. It also worked on unfinished answers without extra training.
- **For our paper:** A candidate for the general failure predictor inside our baseline. If we use a simpler probe, we should say why.
- **Careful:** The abstract does not report a difficulty-only baseline or a within-question score, so we do not know how much of the result is question difficulty.

<a id="kadavath2022know"></a>

#### Language Models (Mostly) Know What They Know

Kadavath et al. (2022, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2207.05221) · [Consensus](https://consensus.app/papers/details/w:659b07a0-9653-4ace-909b-f4b0445b3a12/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `kadavath2022know`

- **Question:** Do language models know what they know?
- **What they did:** They asked models to judge their own answers. They also trained models to say, before answering, how likely they are to know the answer.
- **What they found:** Larger models gave well-matched probabilities on multiple choice and true or false questions when the format was right. Models could predict whether they know an answer, but these probabilities were poorly matched on new tasks.
- **For our paper:** This is the classic start of the area. It is why our baseline must include the model's own uncertainty, and why ranking and calibration must be reported separately on Granite.
- **Careful:** The good calibration depends on the question format. People often quote the title and forget this.

<a id="miltenburg2021prereg"></a>

#### Preregistering NLP research

van Miltenburg et al. (2021, NAACL, published). [Paper](https://doi.org/10.18653/v1/2021.naacl-main.51) · [Consensus](https://consensus.app/papers/details/w:f007edab-1bc2-44f3-b241-be2094536121/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read only the abstract · BibTeX key `miltenburg2021prereg`

- **Question:** Should language technology researchers write down their plan before the study?
- **What they did:** They explain preregistration, which means writing what you will do and expect before you do it. They give question lists for different kinds of studies.
- **What they found:** They say the practice is growing in medicine and psychology but is rarely discussed in this field. They argue for registered reports.
- **For our paper:** It supports filing our rules before any model runs on the sealed graphs, and opening Granite's outcomes only once.
- **Careful:** It is an argument and a guide, not an experiment which proves that preregistration improves results.

<a id="ovadia2019shift"></a>

#### Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift

Ovadia et al. (2019, NeurIPS, published). [Paper](https://arxiv.org/abs/1906.02530) · [Consensus](https://consensus.app/papers/details/w:eb7e1f35-653c-4cf7-bf09-e1643a78af34/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `ovadia2019shift`

- **Question:** Can we trust a model's confidence when the data changes?
- **What they did:** They compared many uncertainty methods on classification problems while the test data moved away from the training data.
- **What they found:** Fixing confidence after training, using data like the training data, was not enough when the data changed. Some methods that average over several models did well.
- **For our paper:** A probability calibrated on our practice maps may be wrong on the held-out map type or on Granite. So we report calibration there and do not assume it.
- **Careful:** The study is on classifiers, not on language model agents.

<a id="dror2017replicability"></a>

#### Replicability Analysis for Natural Language Processing: Testing Significance with Multiple Datasets

Dror et al. (2017, TACL, published). [Paper](https://doi.org/10.1162/tacl_a_00074) · [Consensus](https://consensus.app/papers/details/w:0da5bbc2-12e5-4812-8d59-30b22e0d72d6/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read only the abstract · BibTeX key `dror2017replicability`

- **Question:** How do we test one method on many data sets without fooling ourselves?
- **What they did:** They propose a framework for many comparisons at once and use it on four language tasks.
- **What they found:** They show that testing on many data sets without correction can lead to wrong conclusions, and that a proper framework is useful in practice.
- **For our paper:** It supports sharing the error level over our three main claims, and using Holm's step-down rule over the four models in H1.
- **Careful:** Correction covers only the tests we count. Trying many scores on development data is safe only if the final test data stays sealed.
