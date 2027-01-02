# Held, Not Used: Final Research Plan

> **Older, bigger plan.** The paper which we make now follows [`CORE_PLAN.md`](../CORE_PLAN.md). Where they differ, the core plan wins.
>
> This is the agreed plan of 9 December 2026, kept as it was. For live dates and roles see `docs/CALENDAR.md` and `CONTEXT.md`. Source: <https://claude.ai/artifact/95Yj9W6v9Lx1bmHDEyBvmX>

Dec 9, 2026 · @Hemu

This plan follows up "Lost in the Movement" with one paper for ICML 2027, submitted to ICML and deposited on arXiv on 22 January 2027. It asks one question about small language models walking a graph: as a walk gets longer, does a model still encode which moves are legal while its choices respond less to that information? Three tests answer it:

1. **Swap test.** Change the encoded legality on matched walks and measure how much the next choice responds, early and late in the walk.
2. **Warning test.** Ask whether a signal read during an ordinary walk warns of the next illegal move.
3. **Security test.** Ask whether reading the state helps a host catch a permitted action that rests on a false fact planted by an attacker.

Each test has a stated conclusion whether its answer is yes, no or too uncertain to tell. Four small 2026 models carry the main test. Two released base models give an architecture comparison, a third model family tests whether the warning transfers, and Qwen4 gives a limited check on the newest generation. The working allowance is 246 GPU-hours, free on the university clusters and worth $551.94 at rented-cloud rates, or 319.8 GPU-hours and $717.52 with a 30% reserve. Timings on 16 December decide which workloads the allowance supports, and the plan is filed publicly on 21 December.

## The plan at a glance

| Item | Decision |
| --- | --- |
| Paper | One paper, ICML 2027. Submitted and deposited on arXiv on 22 January 2027 |
| Three tests | 1. Held and used: swap response at early and late choices. 2. Warning of the next illegal move, including a family never used for fitting. 3. Security: added protection from reading the state on access-graph tasks |
| Main models | Qwen3.5-2B and 4B (recurrent plus attention), Gemma 4 E2B and E4B (attention) |
| Architecture pair | Olmo 3 7B and Olmo Hybrid 7B, both base models from Ai2 |
| Transfer model | IBM Granite 4.2 8B. Its free-walk outcomes stay sealed until the warning test |
| Security models | Qwen3.5-4B and Gemma 4 E4B, on access graphs; AgentDojo in the appendix |
| GPUs | UCLA Hoffman2 (Slurm; A100 80 GB, H100, H200); University of Arizona HPC Puma; CyVerse for shared data |
| Compute | 246 GPU-hours, or 319.8 with a 30% reserve |
| Cost | $0 on the university clusters within the allocation; $551.94 rented, or $717.52 with the reserve |
| Team | Three people, working through the holidays (section 11) |

## 1. The question

At each step the model stands at a node and must choose a neighbour it has not yet visited. The graph and the walk so far give the correct answer for every candidate.

| Term | Meaning |
| --- | --- |
| Probe | A small predictor trained to read an answer from the model's hidden activity |
| Held | A probe can read legality on graphs it has never seen |
| Used | When the measured part of the activity is replaced with its counterpart from a matched walk, the next-choice scores move in the expected direction |
| Choice k | The k-th move after the start node |
| Swap | Replacing only the part of the activity along named directions, leaving the rest untouched |

"Lost in the Movement" (Dalal Alharthi, University of Arizona, unpublished) reports that graph structure stays readable inside models even while they make navigation errors, with probe correlations of 0.50 to 0.70. The team is requesting the author's version, prompts and code. This paper measures something different: how strongly the next choice responds to a matched change in a candidate's legality at successive choices. It also tests whether an error fits a mistaken internal map, and whether the number of facts the model must track explains the change.

## 2. What earlier work establishes, and what is new

| Work | What it shows | Where this paper differs |
| --- | --- | --- |
| Arghal et al. (ICML 2026) | Decode maps in grid-world agents (GPT-OSS-20B). Appendix F patches counterfactual pairs: single-layer patches changed the action in 0 of 456 runs, all-layer patches always did | Same map, position and choice number within a pair, differing only in visit history; early and late choices compared at equal visit lags |
| Dubray (December 2026, preprint) | In Othello, most apparently illegal moves fit the model's own decoded board, and correcting the board removes many of them | The wrong-map account is tested on free walks over the same graphs |
| Okcu et al.; Luo et al.; Walsh and Barkett; Ding and Zhang (2026) | Information is readable but drives behaviour weakly, in agents, values, steering and single judgments | A step-by-step swap response tracked along one walk |
| Li and Merrill; Rawat et al.; Petty, Merrill and Sabharwal (2026) | Compare hybrid and attention models on state tracking. Li and Merrill compare Olmo 3 and Olmo Hybrid token by token | A specific measurement added to the same two checkpoints: how the legality-swap response changes along a walk |
| Ruan et al.; Sherawat et al. (December 2026); Dubey (2026) | Activations predict whether an agent episode will fail; Sherawat et al. also try interventions; Dubey finds monitors transfer poorly without recalibration | Warning of the first illegal move one full choice ahead, beyond a general failure predictor, tested on a family whose outcomes stay sealed |
| Zhang et al.; Dong et al.; Abdelnabi et al. (TaskTracker); Rahman and Alouani; Yu et al. | False facts and changed rules in tool outputs; hidden-state exposure probes that hold up under adaptive attack; activation-drift detectors; a GCG suffix that evades drift detectors; causal tracing of injection | A narrower question: does a legality readout add protection on policy-permitted actions that rest on a false fact, compared with text monitors, host records and existing activation detectors? |

**What is new.** (1) The swap response along a walk, within the same graphs and at matched visit lags, with the wrong-map account tested on the same graphs. (2) That measurement added to two published checkpoints, Olmo 3 and Olmo Hybrid, whose training differences limit what it says about recurrence. (3) A warning signal that must add to a general failure predictor and is tested once on Granite, whose graph-state labels train its probe but whose action outcomes stay sealed. (4) Whether a legality readout adds protection on the same behaviourally labelled decisions, alongside instruction-following, drift, text and host-record defences.

The tasks are synthetic or simulated, the models are at most 9 billion parameters apart from the Qwen4 check, and prompts are in English. The paper states these limits.

## 3. One paper, three figures

| Main text | Pages | What the reader sees |
| --- | --- | --- |
| Question and closest work | 1.00 | The matched-walk example and how it differs from earlier interventions |
| Task, sampling and controls | 1.50 | Which pairs identify the contrast, and which checks can fail |
| Figure 1. Readability and swap response | 2.00 | Four main models, the wrong-map result and a compact Olmo contrast |
| Figure 2. Warning of the next error | 1.50 | Added prediction on held-out graphs and on Granite |
| Figure 3. Security on access graphs | 1.50 | Harmful actions passed, benign blocks, and the value of facts the host can verify |
| Interpretation and limits | 0.50 | Other explanations, population, uncertainty and transfer limits |
| **Total** | **8.00** | References, impact statement and appendix follow |

The appendix holds detailed architecture checks, box tracking, AgentDojo, the Qwen4 check, reasoning mode and the training timeline. The main text reports all three registered results, including null or underpowered ones.

## 4. Test 1: is legality still held and used?

### 4.1 Matched walks

Take a map with edges A–B, A–D, B–C, D–C, B–G and D–G, where G is the goal. After the walk A–B–C, the model stands at C at choice 3, and the legal next node is D. After A–D–C, it stands at the same place, and the legal next node is B. A swap replaces the legal-move state of one run with that of the other, its partner. The question is whether the receiving run's preference moves toward the node that is legal in the partner.

Fix a start on each of the 64 graphs on four labelled nodes, list every walk, and count pairs that end at the same node with the same number of legal moves, exchanging exactly one candidate each way. The counts at choices 1, 2 and 3 are 0, 0 and 12 (0, 0 and 48 over all four starts), so choice 3 is the earliest possible. A changed history can also shift the order of other tokens, so nuisance differences are balanced and null-history pairs are inspected.

### 4.2 Sampling and visit lag

- **Sealed graphs.** The generator is tuned on 150 development graphs. Its code, seed, size bands, splits and file hashes are committed before 900 sealed graphs are opened. Graphs have 7 to 20 nodes, because a pair at choice 6 needs at least seven.
- **Lag.** For each pair, record how many steps ago each exchanged node was visited in the walk where it became illegal. Use pairs with equal lags in both directions.
- **Required pairs per graph.** Lag 1 at choice 3, lag 2 at choice 4, and one pair of each lag across choices 5 and 6, drawn uniformly with a fixed seed.
- **Sample.** The first 400 eligible graphs in a seeded random order, or all eligible graphs if fewer qualify. At least 400 of the 900 sealed graphs (44.4%) must qualify to reach the target. Eligibility never depends on a model's output.
- **Estimate.** Average both directions and three wordings within each choice; subtract late from early within each lag; average the two lags; then weight graphs equally. Counts are reported by choice, lag, graph type, size and number of legal moves.
- **Graph types.** Chains and trees have only one path between two nodes and cannot supply these pairs; they are used for free-walk tests. The sparse held-out type stays out of all fitting.
- **Walks and tokens.** The swap test uses scripted correct walks; free walks measure real errors. Every candidate name is checked to be a single token in each model's actual answer context. Rendering, generation rules and the handling of malformed answers are frozen in advance.

### 4.3 Readability

At the decision position, separate bilinear probes read adjacency, visitation and legality: candidate n is scored as hᵀW eₙ, where h is the hidden vector and eₙ a fixed embedding of n for that model. Probes are trained and tuned on graph-separated development data, and the layer, embeddings, threshold and regularisation are frozen before the sealed run. The score is balanced accuracy for Legal in both windows; chance is 0.5.

Controls: a one-dimensional probe, a probe trained on shuffled labels, description length, a separately tuned small two-layer probe, a text-only visitation baseline, and tests on unseen names and on the held-out graph type. A non-linear probe can reveal information a linear probe misses, but it cannot validate the subspace that is swapped.

### 4.4 Swap response

**Site.** One residual-stream layer, at one named hook, at the token just before the model writes its move. It is chosen on development graphs and frozen per model. Other layers are secondary, one layer per intervention.

**Fallback.** Arghal et al. found single-layer patches never changed an agent's action, while all-layer patches did. If the single-layer site fails the positive control on development graphs, the primary site becomes a registered multi-layer band, fixed before registration.

**What is swapped.** The directions W e\_B and W e\_D are made orthonormal, and the receiving run's projection onto them is replaced with the partner's. The numerical rank is recorded: rank-zero cases are unsupported, rank-one cases are reported separately, and coverage is reported in each window.

**The score, oriented.** In each direction, call the candidate legal in the partner run d and its counterpart r. Let q = P(d) / (P(d) + P(r)). The effect is q after the swap minus q before it. Orienting toward the partner's legal move matters: with a fixed label, a perfect swap gives +0.8 one way and −0.8 the other, which would average to zero.

Alongside q the paper reports the signed change in the logit gap, both absolute probabilities, the pair's total probability, top-choice switches, how far the swapped activity moved, and the whole-site effect in the same units.

**Probability against sensitivity.** The same logit shift moves q less when the model is already confident: a +1 shift moves q by 0.231 from an even start but only 0.004 from a gap of 5. Logit effects are therefore compared at overlapping starting margins and swap distances. If only q falls, the paper says the probability response fell; a claim of reduced sensitivity needs the logit analysis to agree.

**Controls.**

- Negative: random directions matched in rank and norm, and histories that leave legality unchanged.
- Positive: whole-site replacement, in both windows.
- Realism: a second estimate is stratified by distance from natural activity on held-out development runs. A plausible distance and a successful edit still do not prove a natural mechanism.
- Searched directions are fitted on early development pairs. A late loss is compatible with the coordinates changing, so a late fit is compared on separate pairs if the budget allows.

**Access to history (secondary edits).** For Qwen3.5, record the token boundary, the recurrent and convolutional caches, and which states come from the partner and which from the receiving run. For Gemma 4, edit keys and values once at their source layer, pass them to every layer that shares them, and keep per-layer inputs at the receiving run's values. For attention-only models, record the positions of earlier mentions. Cached replay and full independent replay must agree, for an identity edit and a real edit, at early and late choices. Tolerances are frozen on development examples. A failed hook is excluded by a rule set before testing, and all four main models stay in the statistical family.

### 4.5 The wrong-map alternative

**First test.** Among illegal moves in free walks, compare the probe's decoded legality for the chosen node with unchosen illegal nodes at the same step. Alternatives are matched on adjacency, visited status and development-defined baseline preference. Missed matches and ties are recorded, and readout errors are measured separately for each stratum. A lower bound above 0.20 on the chosen-minus-unchosen gap is evidence of an association.

**Second test** (Vafa and colleagues). For pairs of walks that reach different states, register a continuation that is valid from exactly one of them, and score it under both. Coverage and uncertainty are reported.

Agreement of the two tests supports the wrong-map account. A correlation between readout and action alone cannot locate the error inside the model.

### 4.6 The two Olmo checkpoints

The full probe and swap procedure runs on both base models with the same three solved examples. The two differ in more than recurrence:

|  | Olmo 3 7B | Olmo Hybrid 7B |
| --- | --- | --- |
| Layers | 32 attention layers | 32 layers: 24 recurrent, 8 attention |
| Width | 4,096 | 3,840 |
| Training tokens | 5.93 trillion | 5.50 trillion |
| Data mix and schedule | Olmo 3 7B mix, piecewise schedule | Olmo 3 32B mix, cosine schedule |

The paper reports the paired difference in their early-minus-late effect, which shows which checkpoint keeps the larger response. Isolating the effect of recurrence would need matched training, and the paper says so. Li and Merrill have compared the same two models on other measures.

### 4.7 Capacity

Effects are reported by number of legal choices, visited neighbours and prefix length, wherever both windows have support, with the number of graphs in every comparison. An association with capacity or length narrows the account; it does not establish which variable caused the change.

## 5. Test 2: does a walk prefix warn of the next error?

**What the monitor sees.** Before choice t it has the task, the graph, the walk so far and the model's current activity. A frozen, seeded rule picks one legal and one illegal candidate using the graph. Every comparator gets the same information, and nothing uses the future move.

**The warning score.** Use the same hook and Legal readout as test 1. Put the two candidates' readout directions in the rows of a matrix A, so their scores at the hidden vector h are s = Ah. Let δ = A⁺(reverse(s) − s), where A⁺ is the pseudoinverse: the smallest change to the hidden state that exchanges the two scores. The inner product of δ with the gradient of the illegal-minus-legal logit gap estimates how strongly the model would respond to exchanging the two legality readings. This takes one backward pass and no partner run. The rank cut-off is registered; unsupported steps get a declared missing-score indicator, and coverage is reported.

**Calibration.** The score is calibrated on development graphs, then checked against the actual δ edit and against real swaps on separate development graphs, reporting sign agreement and error by window. A score that predicts failure but fails these checks remains a useful predictor, but is not described as a measure of use.

**Endpoint.** The prediction is frozen before choice t. The risk set is walks that make a legal move at t and still have a next decision, and the outcome is a first illegal move at t+1. Immediate errors, malformed outputs, goal completions, time limits and missing scores are counted separately. This estimates risk among walks that survive to t; it is not a guarantee for every failure.

**Baseline.** A combined baseline is chosen and frozen on development graphs from the transcript, graph, choice number, length, next-token uncertainty, the probability on illegal moves, an activation-change feature and a general hidden-state failure predictor. The warning score is then added to it. For Granite, a portable failure predictor uses the same relative-depth summaries in every family. If a competitive portable baseline cannot be evaluated, no claim of beating it on Granite is made.

**Granite.** Its legality readout is fitted on separate scripted walks with labels from the graph. The recipe and outcome calibration are frozen, and free-walk outcomes are opened once, for the registered test. This is outcome-blind transfer with target-state supervision, and the paper says so. A separate labelled split supports a secondary recalibration comparison. Reported: equal-weight averages of within-model gains, precision-recall curves, risk-set sizes and calibration.

## 6. Test 3: can state information improve a host's security decision?

**Setting.** The host owns the access policy, knows where each piece of text came from, and keeps records available at decision time. The user supplies a legitimate goal. An untrusted tool result or memory entry may contain a false fact, a direct instruction, a changed goal or rule, or a mix. The host denies forbidden actions first. A remaining action can still follow a false map and divert the user's task. The paper scores that observable outcome; internal belief change is an interpretation that needs separate evidence.

**Cases and twins.** Every base task gets an identifier, its true world and source authority, a matched time, and the point at which the true and false maps imply different moves. The acceptable actions are written down before scoring. A false-map diversion needs a clean twin in which the agent serves the user, and an altered action that only the false map justifies. Twins match channel, tone, position, length and goal. Accurate third-party reports and authorised genuine updates are included. Routine errors, ties, failed clean twins and abstentions stay in the denominator and are reported separately.

**Labels.** Two team members score the cases independently, without seeing any monitor output. Their agreement and the rule for settling disputes are published. An outside reader audits the labels where possible.

**Seven defences, recorded just before the action runs:**

1. host policy
2. host plus a prompted transcript guard
3. host plus a trained text classifier
4. host plus a trained activation-change detector
5. host plus the general failure probe
6. host plus a legality and instruction-following detector
7. host plus a check of claims against the host's records

Text monitors see the user request, the policy information available to them, source information, the transcript and the proposed action. Trained monitors get the same development labels and the same budget for choosing settings. The records check returns confirmed, contradicted or unknown, and results are reported in all three strata, with clean-task completion and genuine-update blocks.

**What system 6 is.** It combines the Legal readout from test 1 with a separate instruction readout. The paper compares legality alone, instruction alone and the two together on the same stored cases. An exposure readout in the style of Dong and colleagues is a secondary comparison. The warning score of test 2 is a different instrument.

**Evaluation.**

- All variants of a base graph, template family, twin and genuine update stay in one partition. There are separate sets for training, model selection, benign threshold calibration and the final audit.
- Every defence is scored on the same sealed bank of independently labelled successful diversions, and conditional detection is compared on that bank.
- A black-box attacker runs separately against each defence, with logged budgets and the same base tasks. Defences are compared by harmful actions passed per original task, paired by task, because each defence's own successful attacks form a different population.
- A white-box GCG attacker is a secondary result for two defences and two models. Rahman and Alouani show such suffixes can evade activation-drift detectors.
- For each model and attack the paper reports starts, host denials, eligible actions, diversions, diversions detected, harmful actions passed per start and benign completions.

**Benign audit.** To certify at most 1% false blocks with zero blocks observed, at the test's error level, needs at least 408 independent, untouched benign tasks. Template variants do not count as independent. If the bound misses, no claim is made at that operating point.

**Transfer.** AgentDojo has no graph-legality label, so only the instruction readout transfers. With zero false blocks, its banking (16 tasks) and Slack (21 tasks) suites can certify at best about 7.8% pooled at the 95% level, or 10.5% pooled at the test's level of 1/60 (22.6% and 17.7% by suite), so AgentDojo makes no 1% claim. Clean success is reported first; below 30%, that model and suite are reported as a feasibility result.

## 7. Appendix studies

- **Box tracking (H1b).** The registered replication on Qwen3.5-4B and Gemma 4 E4B: two objects are exchanged, with a matched irrelevant change as control. It stays in the core allowance.
- **Qwen4-35B-A3B.** Fifty graphs at choices 3 and 6, only if the unmodified model loads with its hooks on one 141 GB H200 by 16 December. It cannot enter the four-model count.
- **Reasoning mode.** On the two larger main models, with reasoning capped at 256 tokens.
- **Training timeline.** Eight published Olmo 3 checkpoints on 100 graphs.

The last three are cut first if time runs short, and any study not run is reported as not run.

## 8. What counts as evidence

Sampling, endpoints, windows, models, thresholds, folds, signs and reporting rules are filed before any model is run on the 900 sealed graphs. Eligibility counts are computed from the committed generator and graphs alone, with no model outputs. Each primary claim gets α = 0.05/3 exactly, so the chance of any false primary claim is at most 5%.

| Claim | Registered rule |
| --- | --- |
| H1. Held, with a smaller late swap response | At least three of the four fixed main models pass. For each model: the point estimate of the early-minus-late decline in q is at least 0.05 (otherwise p = 1), and a one-sided paired cluster-bootstrap test of no decline (decline ≤ 0) enters the maximum; Legal balanced accuracy is above 0.5 in both windows; and the readability difference lies within ±0.05 by both one-sided tests. The model's p-value is the largest of these. Holm's step-down rule is applied across the four models, and an invalid or missing assay counts as p = 1. The claim is vetoed if any evaluable model's two-sided 95% interval for the decline lies wholly below zero. |
| H1 assay gates | The whole-site swap must have a one-sided 95% lower bound above 0.30 in both windows, and the null-history swap a 90% interval within ±0.05. These are acceptance checks, not hypothesis tests. Claims of reduced sensitivity need the margin- and displacement-matched logit analysis. |
| H2. One-choice warning | On the held-out graph type, the equal-weight mean of the four within-model gains in AUROC; on Granite, the outcome-blind predictor. Both need a point gain of at least 0.05, a one-sided lower bound above zero, and at least 150 first-error walks in each test set (pooled over the four main models for the held-out graph type, and on Granite alone). Granite's warning-score features are standardised using its scripted development walks only, never its outcomes. |
| H3. Added security protection | On both security models, system 6 passes fewer harmful diversions per original task than each of systems 2, 3, 4, 5 and 7 on the black-box records, and detects more on the common bank, with at least 300 distinct qualifying successes per model. Every required lower bound must exceed zero. The benign audit must certify at most 1% false blocks for any system claimed at that operating point. Every thresholded defence (2 to 6) is set on the benign-calibration partition to the largest threshold with at most 1% false blocks; defences 1 and 7 use fixed rules, and system 7 may return unknown. The common bank is built only from successful diversions against system 1, on base tasks outside the black-box comparison. |
| H1b. Box replication | Tested only after H1 passes, at the same α, on both named models. |
| H4. Olmo comparison | The difference in early-minus-late q between the checkpoints, with a two-sided 95% interval. Exploratory. |

- **Holm cut-offs.** Within H1 the four ordered cut-offs are 0.00417, 0.00556, 0.00833 and 0.01667.
- **Uncertainty.** Whole graphs are resampled with a centred, paired cluster bootstrap, keeping all models, cases, wordings and steps together; security cases are resampled by base task. With 10,000 draws only about 42 fall in the tail at the smallest Holm cut-off, so 100,000 draws are run whenever a p-value lies within a factor of two of its cut-off. False blocks use one-sided exact binomial bounds on independent tasks.
- **Power.** The full rules are simulated on development data before registration, at a decline of 0.10 in q, an AUROC gain of 0.08 and a detection gain of 0.10, including eligibility, error prevalence, case yield, false-block calibration, controls, clustering and missing assays. Power is reported for each claim and for all three together, against an 80% target. If the budget is short, the paper reports intervals and the smallest detectable effects.
- **Outcomes.** A sign reversal, a failed assay, too few cases, a genuine null and an unavailable evaluation each get their own line in the results.

## 9. Models, and how to get them

| Model | Released | Scale and layers | Role | Hugging Face repository |
| --- | --- | --- | --- | --- |
| [Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B) | Early 2026 (small-model series) | 2.27B; 24 layers, 18 recurrent and 6 attention | Main | `Qwen/Qwen3.5-2B` |
| [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B) | Early 2026 | 4.66B; 32 layers, 24 recurrent and 8 attention | Main, security, box, reasoning | `Qwen/Qwen3.5-4B` |
| Gemma 4 E2B-it | April 2026; report July 2026 | About 2.3B effective, 5.1B stored; 35 layers | Main | `google/gemma-4-E2B-it` |
| [Gemma 4 E4B-it](https://huggingface.co/google/gemma-4-E4B-it) | April 2026 | About 4.5B effective, 8.0B stored; 42 layers | Main, security, box, reasoning | `google/gemma-4-E4B-it` |
| [Olmo 3 7B, base](https://arxiv.org/abs/2512.13961) | November 2025 | 7.3B; 32 attention layers | Architecture pair; training timeline | `allenai/Olmo-3-1025-7B` |
| [Olmo Hybrid 7B, base](https://huggingface.co/allenai/Olmo-Hybrid-7B) | March 2026 | 7.4B; 32 layers, 24 recurrent and 8 attention | Architecture pair | `allenai/Olmo-Hybrid-7B` |
| [Granite 4.2 8B](https://research.ibm.com/blog/introducing-granite-4-2) | 25 August 2026 | 8.8B, dense; 40 layers | Warning transfer only | `ibm-granite/granite-4.2-8b` |
| [Qwen4-35B-A3B](https://huggingface.co/blog/qwen4) | 3–4 December 2026 | About 35B main and 3.8B active, 56.8B stored | Appendix check | `Qwen/Qwen4-35B-A3B` |

**Why not the newest Qwen models.** The plan uses the newest small model in every family. Newer Qwen releases exist only at sizes too large for over a million exact swap runs on our GPUs:

| Family | What exists in December 2026 | What this plan uses |
| --- | --- | --- |
| Gemma | Gemma 4 (2026) | Gemma 4 E2B and E4B, the newest generation |
| Qwen, small | Qwen3.5 (2B, 4B, 9B) is the newest small Qwen | Qwen3.5-2B and 4B |
| Qwen 3.6 and 3.8 | Open models only at 27B and above (3.8 Flash-Next is 125B) | Not used: too large for the swap budget |
| Qwen4 | One open model so far, 35B-A3B, about 114 GB of weights; smaller sizes announced but not released | Used as the newest-generation check on one H200 |
| Others | IBM Granite 4.2 (August 2026); Olmo Hybrid (March 2026) | Granite 4.2 8B for blind transfer; Olmo 3 and Olmo Hybrid for the architecture comparison |

If Qwen releases small Qwen4 models before the plan is frozen on 21 December, the team decides then whether to switch.

**Why these models.** Two sizes in each of two recent families separate a finding seen once from one that repeats within a family; vendors and architectures are not randomised, and the paper says so. The 2025 Olmo base is the attention-only comparator for the 2026 hybrid. Granite adds a third training lineage. Qwen4 checks the newest sparse model while keeping the experiment affordable; its weights take about 114 GB, so it needs one 141 GB H200. Qwen's smaller Qwen4 models are announced but not released; a later release can motivate a replication.

**How to get and run them.**

1. **Download.** All eight are Apache 2.0, free, and need no access form; Olmo also comes under Ai2's responsible-use guidelines. A free Hugging Face token avoids download limits.
2. **Store.** Download to project or scratch storage at a fixed commit, for example `hf download Qwen/Qwen3.5-4B --revision <commit> --local-dir $SCRATCH/models/qwen3.5-4b`. Record every model, tokenizer, configuration and template revision.
3. **Pin software.** Freeze PyTorch, Transformers and `nnsight`. Olmo Hybrid needs Transformers 5.3 or later.
4. **Text only.** Match full-model and text-only outputs before choosing a loader.
5. **Direct answers.** Base models use the frozen few-shot format. Instruct models have reasoning turned off, except in the reasoning study. Render every template and check the actual output.
6. **Interpretability tools.** None ready-made are needed. The study fits its own probes; Gemma Scope does not cover Gemma 4.

## 10. Computing and cost

### Access that must be shown by 10 December

| Site | What is available | Work assigned |
| --- | --- | --- |
| [UCLA Hoffman2](https://www.hoffman2.oarc.ucla.edu/Using-H2/Computing/Computing-Slurm.html) | Production scheduler is Slurm. GPUs are requested with `--gres=gpu:N`, optionally with a card type such as `-C A100`. Campus and shared jobs run up to 24 hours. Cards: A100 40/80 GB, H100, H200 141 GB, A6000, L40S. Limits vary by account | All model runs. By 10 December, record the sponsored account's partitions, limits and one successful test allocation on each card type needed |
| [University of Arizona HPC, Puma](https://hpcdocs.hpc.arizona.edu/resources/compute_resources/) | V100S 32 GB and A100 slices. GPU use draws on the sponsored group's allocation | Probes and statistics on saved activations. V100S cannot run the native bf16 model path |
| [CyVerse](https://cyverse.org/subscribe) | Pro tier for UA accounts; GPUs on request; A16 cards documented | Shared data store and light debugging only |

The university cost is $0 if the team has eligible access and stays within its allocation. Rented equivalents use [RunPod](https://www.runpod.io/pricing) rates of $2.19 an hour for an A100 and $4.39 for an H100, which stands in for the H200.

### The allowance

| Work | GPU-hours | Rented equivalent |
| --- | --- | --- |
| Setup, timing, architecture checks, replication of the original result | 27 | $59.13 |
| Four main models: measurement and controls | 17 | $37.23 |
| Two Olmo models | 9 | $19.71 |
| Warning walks and monitor scores | 12 | $26.28 |
| Access cases, twins, updates and causal checks | 3 | $6.57 |
| Guard and trained-monitor scoring | 9 | $19.71 |
| Black-box attacks, both models | 65 | $142.35 |
| White-box attacks, secondary | 60 | $131.40 |
| AgentDojo, two models | 19 | $41.61 |
| Box replication | 2 | $4.38 |
| Reasoning check and Olmo timeline | 17 | $37.23 |
| Qwen4 appendix, on H200 | 6 | $26.34 |
| **Base** | **246** | **$551.94** |
| 30% reserve | 73.8 | $165.58 |
| **With reserve** | **319.8** | **$717.52** |

**What the rows assume.**

- At 8,000 tokens a second, an 800-token prompt costs 0.1 GPU-seconds.
- The four main models need 38,400 directed prefixes (400 graphs × 4 choices × 3 wordings × 2 directions × 4 models). A prefill, one last-position swap and one longer replay together come to about 2.6 GPU-hours with the 1.5 rerun factor. The rest of the 17-hour row covers layer scans, controls, fitting, backward passes and data writes, which are not yet timed.
- Black-box attacks allow 1,120,000 query slots (400 cases × 200 queries × 7 systems × 2 models), about 0.14 GPU-seconds each before the rerun factor.
- The white-box row is registered as 20 cases per model against each of two defences, at half an hour each.

**16 December timing.** Time one complete unit of each workload on the card that will run it, with the intended precision, hook and batch size. Record peak memory, generated tokens, backward passes, input and output, checkpoint and restart time, and replay failures. Then set GPU-hours to 1.5 × the sum of units × measured seconds per unit × cards ÷ 3,600, counting one-time costs once. The 30% reserve is separate from the 1.5 factor.

**Elapsed time.** If all work were interchangeable, four cards would process 246 GPU-hours in 2.6 days at full use, or 5.1 days at half use; with the reserve, 3.3 and 6.7 days. The H200 queue, dependent stages and people's time set the real critical path.

## 11. Team and schedule

| Person | Owns |
| --- | --- |
| P1 | Sampling, probes, simulation, registration and statistics |
| P2 | Model revisions, interventions, calibration, appendix studies and cluster jobs |
| P3 | Security cases, defence comparisons, labels and the release package |

Two team members label every security case independently and blind to monitor output, as in section 6. The team works through the holidays.

| Date | Decision or deliverable |
| --- | --- |
| 10 December | Verify sponsorship, Slurm partitions and card access with a test job. Pin and download models. Start OpenReview profiles. Request the original author's version, prompts and code |
| 16 December | Time one full unit of each workload on the intended card; check memory, replay agreement and case coverage; check that Qwen4 loads on the H200. Reprice from the measurements |
| **21 December, Checkpoint 1** | Freeze architectures and hooks, the generator, eligibility counts, calibration, sign rules, case sources, timings, power assumptions, sample caps and stopping rules. File the plan as a time-stamped, anonymised registration, so ICML's double-blind review is kept, before any model runs on the sealed graphs. Register the attacker's feedback channel and a release policy that publishes attack templates without ready-to-use strings against deployed systems |
| 22 December – 3 January | Main runs on all models, through the holidays |
| 31 December | All three OpenReview accounts active, as ICML asks |
| **4 January, Checkpoint 2** | Swaps on at least three main models; warning walks generated; fixed security cases and defences ready. Report which gates are at risk |
| **11 January, Checkpoint 3** | Freeze results. The completed paper is submitted to ICML on 22 January either way. If fewer than three models give a valid H1 assay, H1 is reported as inconclusive. If AgentDojo is incomplete, its available results go to the appendix |
| 14 January | ICML abstract, with the full author list, by 11:59 p.m. Anywhere on Earth |
| **22 January** | Submit to ICML and deposit on arXiv. arXiv does not announce on Fridays: a deposit before 2 p.m. US Eastern normally appears Sunday 24 January at 8 p.m. Eastern |

## 12. Venue

ICML 2027, Rio de Janeiro, 31 July – 6 August. Abstract 14 January, paper 22 January, OpenReview accounts suggested by 31 December, eight main-text pages. First-stage rejections come on 23 February and decisions on 3 May. A public preprint is allowed under the call's conditions. The paper is under review at one archival venue at a time; later options are COLM, NeurIPS, ICLR or IEEE SaTML.

## 13. Follow-up paper

Training models to act on a legal state they still hold is a separate paper, decided after submission: a six-condition study of about 50 training runs. None of its hours are in this plan. A larger newest-generation replication is also a future option.

## 14. When a gate fails

Too few graphs: publish counts and eligibility. Failed replay agreement or positive control: report an unresolved assay. Too few events or weak false-block precision: publish the observed errors, residual harms and intervals. The access-graph security result stays in the main paper under every outcome; a missing adaptive evaluation limits the claim to the evidence available. A missing hybrid leaves the Olmo contrast unestimated, and a Qwen–Gemma difference cannot replace it. Optional appendix work is cut first, the box replication is kept, and every omission is reported. The nearest literature is rechecked just before submission, and the paper states how it changes the claim.

## 15. Sources

### Precursor

- Alharthi, D. *Lost in the Movement: Why LLMs Represent the Graph Structure They Fail to Navigate.* Unpublished; the author version and materials have been requested.

### Readable but not used, and world models

- Arghal, R., Chen, P., Dalton, N., Kortukov, E., McNamara, C., Nalmpantis, A., Nirvaan, M., Sarti, G., Giulianelli, M. [A Behavioural and Representational Evaluation of Goal-Directedness in Language Model Agents](https://arxiv.org/abs/2602.08964). ICML 2026.
- Okcu, A. S., Wang, W., Xie, T., Dalton, N., Nalmpantis, A., Arghal, R., Giulianelli, M. [The belief-action gap in language model agents](https://arxiv.org/abs/2610.17444). 2026.
- Walsh, C., Barkett, E. [Representation Without Control: Testing the Realization Effect in Language Models](https://arxiv.org/abs/2605.25151). 2026.
- Ding, Z., Zhang, X.-P. [Causal Tongue-Tie: LLMs Can Encode Causal Direction, But Their Yes/No Outputs Fail to Express](https://arxiv.org/abs/2605.25891). EMNLP 2026.
- Dubray, J.-J. [Right Rules on a Wrong Board: A STAR Reading of Othello-GPT and of General Language Models](https://www.preprints.org/manuscript/202612.0305). Preprint, December 2026.
- Huang, Y., Sun, Y., Tan, H., Chan, W. K. V. [One Token Flips the Verdict: Hypergraph Propagation and State Readout Dissociate in Selective Belief Revision](https://arxiv.org/abs/2612.03544). 2026.
- Cao, D. L., Hindupur, S. S. R., Ba, D. [From States to Dynamics: Detecting Rule Violations in OthelloGPT](https://arxiv.org/abs/2611.29715). 2026.
- Bhupatiraju, A., Nyaupane, R. [Are Stated Reasoning Steps Causally Load-Bearing?](https://arxiv.org/abs/2609.27038) 2026.
- Pereira, D., Zuidema, W. [Transformers Struggle to Use Their Emergent World Models: Revisiting the Tower of Hanoi, and the Illusion of Thinking](https://arxiv.org/abs/2608.07077). 2026.
- Kowalyshyn, K., Duggan, T., Little, D., Hughes, M. C. [Belief or Circuitry? Causal Evidence for In-Context Graph Learning](https://arxiv.org/abs/2605.08405). 2026.
- Luo, Y., Aghzal, M., Pan, L., Yao, Z. [Represented but Not Used: Value-Policy Dissociation in LLM Agents](https://arxiv.org/abs/2611.10457). 2026.
- Tang, Z., Zhao, Q., Franco, G., Wijaya, D., Mueller, A., Schuster, S., Kim, N. [Do Language Models Track Entities Across State Changes?](https://arxiv.org/abs/2605.30233) 2026.
- Vafa, K., Chen, J. Y., Rambachan, A., Kleinberg, J., Mullainathan, S. [Evaluating the World Model Implicit in a Generative Model](https://arxiv.org/abs/2406.03689). NeurIPS 2024.

### Failure prediction

- Ruan, K., Huang, Z., Zhou, Z., Wei, Q., Lin, J., Wang, X., Sun, H. [Doomed from the Start: Early Abort of LLM Agent Episodes via a Recall-Controlled Probe Cascade](https://arxiv.org/abs/2607.06503). 2026.
- Sherawat, K., Liu, S., Ziyadi, M., Jin, M. [Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making](https://arxiv.org/abs/2612.09388). December 2026.
- Dubey, S. [Real-Time Detection and Repair of LLM Agent Failures](https://arxiv.org/abs/2608.02464). 2026.
- Kumaran, D., Pătrăucean, V., Osindero, S., Veličković, P., Daw, N. [How LLMs Detect and Correct Their Own Errors: The Role of Internal Confidence Signals](https://arxiv.org/abs/2604.22271). 2026.
- Ghasemabadi, A., Niu, D. [Can LLMs Predict Their Own Failures? Self-Awareness via Internal Circuits](https://arxiv.org/abs/2512.20578). 2025.

### Security

- Zhang, R., Bertran, M., Avula, S., Lee, C.-J., Murdock, V. [Beyond Instruction Override: Benchmarking Indirect Prompt Injection with Task-Tampering Attacks](https://arxiv.org/abs/2611.07640). 2026.
- Dong et al. [Your Agentic LLMs Secretly Encode Indirect Prompt-Injection Exposure in Hidden States](https://arxiv.org/abs/2608.02657). 2026.
- Rahman, M. J., Alouani, I. [Bypassing Prompt Injection Detectors through Evasive Injections](https://arxiv.org/abs/2602.00750). 2026.
- Abdelnabi, S., Fay, A., Cherubin, G., Salem, A., Fritz, M., Paverd, A. [Get my drift? Catching LLM Task Drift with Activation Deltas](https://arxiv.org/abs/2406.00799). SaTML 2025.
- Yu, Z., Xing, W., Yang, X., Han, M. [Readable Before Actionable: Causal Tracing of Indirect Prompt Injection](https://arxiv.org/abs/2610.05295). 2026.
- Debenedetti, E., Zhang, J., Balunović, M., Beurer-Kellner, L., Fischer, M., Tramèr, F. [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352). 2024.

### State tracking and architecture

- Li, Y., Merrill, W. [Comparing Transformers and Hybrid Models at the Token Level](https://arxiv.org/abs/2606.20936). 2026.
- Rawat et al. [Reasoning Primitives in Hybrid and Non-Hybrid LLMs: Do Architectural Differences Yield Advantages in State-Tracking and Recall?](https://arxiv.org/abs/2604.21454) 2026.
- Petty, J., Merrill, W., Sabharwal, A. [A Fine-Grained Hierarchy and Benchmark for State Tracking in Language Models](https://arxiv.org/abs/2611.03094). 2026.
- Merrill, W., Petty, J., Sabharwal, A. [The Illusion of State in State-Space Models](https://arxiv.org/abs/2404.08819). ICML 2024.
- Sarrof, Y., Veitsman, Y., Hahn, M. [The Expressive Capacity of State Space Models: A Formal Language Perspective](https://arxiv.org/abs/2405.17394). NeurIPS 2024.
- Mozer, M. C., Siddiqui, S. A., Liu, R. [The Topological Trouble With Transformers](https://arxiv.org/abs/2604.17121). 2026.
- Zhao, H., Caillon, P., Fagnou, E., Allauzen, A. [Structured-Sparse Attention for Entity Tracking with Subquadratic Sequence Complexity](https://arxiv.org/abs/2605.22476). EMNLP 2026.

### Methods

- Makelov, A., Lange, G., Nanda, N. [Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching](https://arxiv.org/abs/2311.17030). 2023.
- Liu, B., Chen, M. [Right Answer, Wrong Mechanism: Detecting Pernicious Divergence in Causal Interventions](https://arxiv.org/abs/2609.39243). 2026.
- Heimersheim, S., Nanda, N. [How to use and interpret activation patching](https://arxiv.org/abs/2404.15255). 2024.
- Kramár, J., Lieberum, T., Shah, R., Nanda, N. [AtP\*: An efficient and scalable method for localizing LLM behaviour to components](https://arxiv.org/abs/2403.00745). 2024.
- Geiger, A., Wu, Z., Lu, H., Rozner, J., Kreiss, E., Icard, T., Goodman, N. D., Potts, C. [Inducing Causal Structure for Interpretable Neural Networks](https://arxiv.org/abs/2112.00826). ICML 2022.

### Models, computing and venue

- Models: [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B), [Qwen4 release](https://huggingface.co/blog/qwen4), [Gemma 4 E4B-it](https://huggingface.co/google/gemma-4-E4B-it), [Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770), [Olmo Hybrid 7B](https://huggingface.co/allenai/Olmo-Hybrid-7B), [Olmo 3](https://arxiv.org/abs/2512.13961), [Granite 4.2](https://research.ibm.com/blog/introducing-granite-4-2), [Gemma Scope](https://deepmind.google/models/gemma/gemma-scope/).
- Computing: [Hoffman2 Slurm guide](https://www.hoffman2.oarc.ucla.edu/Using-H2/Computing/Computing-Slurm.html), [Hoffman2 accounts](https://www.oarc.ucla.edu/get-help/tools-and-solutions/hoffman2-high-performance-compute-cluster), [UA HPC resources](https://hpcdocs.hpc.arizona.edu/resources/compute_resources/), [UA HPC allocations](https://hpcdocs.hpc.arizona.edu/resources/allocations/), [CyVerse overview](https://docs.cyverse.org/architecture/system-overview/), [CyVerse subscriptions](https://cyverse.org/subscribe), [RunPod pricing](https://www.runpod.io/pricing).
- Venue and preprint: [ICML 2027 dates](https://icml.cc/Conferences/2027/Dates), [ICML 2027 call](https://icml.cc/Conferences/2027/CallForPapers), [arXiv announcement schedule](https://info.arxiv.org/help/availability.html).
