# 3. Probes and swaps: reading and changing the inside

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

## What this area is about

A friend keeps a road map in his bag. You can check the bag and see the map. That does not tell you that he looks at it while walking. To test that, you must secretly exchange the map and see if he turns another way.

We do the same with a language model. Reading its hidden activity with a small trained detector is called **probing**. This is checking the bag. Copying a piece of activity from one run into another is called **patching** or a **swap**. This is exchanging the map. Pushing the activity along one direction is called **steering**. This area asks when these tests can be trusted.

## The story so far

**First, people trusted probes.** Then came doubts. A probe can learn the task by itself, so it needs a control task with random labels [Hewitt and Liang (2019)](#hewitt). Models also store things which their task does not need [Ravichander et al. (2021)](1_held_or_used.md#ravichander2021). A review lists the main weak points, and one is that a probe shows only correlation [Belinkov (2022)](#belinkov).

**Next, people edited the inside.** One line of work removed a property and checked if behaviour broke [Lasri et al. (2022)](#lasri2022usage). Another searched for the directions that act like a named variable. This is distributed alignment search, or DAS [Geiger et al. (2024)](#geiger). A theory called causal abstraction gave these tests one language [Geiger et al. (2023)](#geiger2023abstraction). Practical guides explained which score to use and what each swap can prove [Zhang and Nanda (2024)](#zhang_patch), [Heimersheim and Nanda (2024)](#heimersheim). Much of this work assumes that a concept is a straight direction in the activity [Park et al. (2024)](#park2024linear). Tools such as NNsight made such edits easier to write [Fiotto-Kaufman et al. (2025)](#fiotto2025nnsight).

**Then the edits came under doubt.** A swap of a few directions can wake a sleeping path and look successful [Makelov et al. (2024)](#makelov). Trained edits at random places can work as well as edits at the "right" place [Wang and Veitch (2025)](#wang2025editing). With unlimited freedom, any network can be matched to any algorithm [Sutter et al. (2025)](#sutter2025nonlinear).

**In 2026 the doubts got numbers.** Common edits do move activity away from its natural range [Grant et al. (2026)](#grant2026divergent). In date questions, the directions which a probe read were no closer to the directions that mattered than random ones [Fadnavis et al. (2026)](#fadnavis2026angle). In a bracket task, readable depth could be removed with almost no harm [Sharma et al. (2026)](1_held_or_used.md#sharma2026).

**Steering has limits too.** Its effect varies a lot from input to input [Tan et al. (2024)](#tan2024steering). Plain prompting beat it in a large benchmark [Wu et al. (2025)](#wu2025axbench). Under practical assumptions, it also takes the model to states that almost surely no text can reach [Mishra et al. (2026)](#mishra2026nonsurj).

**Shortcuts have the same story.** Attribution patching estimates many swaps with one gradient, the local slope of the output [Syed et al. (2024)](#syed). It misses effects when the slope is flat or when two effects cancel [Kramar et al. (2024)](#kramar). Most of its error comes from later layers [Zhang and Wang (2026)](#zhang2026lies).

## Where people disagree

- **Is a sleeping path an illusion?** One side says yes [Makelov et al. (2024)](#makelov). The other side says it is normal geometry, and that the test also rejects correct directions [Wu et al. (2024)](#wu_reply).
- **Is DAS the best tool or a risky one?** A benchmark places it first for finding variables [Mueller et al. (2025)](#mueller2025mib). A study with planted pathways shows that it can send most of its successes through a wrong path [Liu and Chen (2026)](#liu_wrong).
- **Does one place hold the answer?** Replacing one token failed completely in one study [Cheng and Zhang (2026)](#cheng2026single). In another, editing one written state worked well, but only after special training [Shih et al. (2026)](1_held_or_used.md#shih2026).

## A checklist before you trust a probe or a swap

1. **Could the probe have memorised?** Give each place name a fixed random label and train again [Hewitt and Liang (2019)](#hewitt).
2. **Is the answer already easy to read?** Try an untrained model and a text-only baseline. Random features can give a good readout [Kutluozen et al. (2026)](#kutluozen2026linear), and dates were readable in an untrained language model [Fadnavis et al. (2026)](#fadnavis2026angle).
3. **Did you choose the layer by a swap, not only by the probe?** The two can disagree [Huang and Chang (2025)](#huang2025counting).
4. **Do the probe directions matter to the output?** Compare them with searched directions and with random ones [Fadnavis et al. (2026)](#fadnavis2026angle).
5. **Did the whole-site swap work?** If not, one place may be too little [Cheng and Zhang (2026)](#cheng2026single).
6. **Did random directions of equal size fail?** If they also work, your directions are not special [Venkatesh and Kurapath (2026)](#venkatesh2026nonident).
7. **Did both candidates' scores move sensibly?** Damage alone can improve a logit gap, the difference between two raw scores [Heimersheim and Nanda (2024)](#heimersheim).
8. **Was there room to move?** At a ceiling, even the sign of a swap can become noise [Reblitz-Richardson (2026)](#reblitz2026calibrate).
9. **How unnatural is the edited state?** Report it [Grant et al. (2026)](#grant2026divergent). Do not treat a small distance as proof [Liu and Chen (2026)](#liu_wrong).
10. **Did you check the gradient against real swaps?** Do it separately for early and late choices [Zhang and Wang (2026)](#zhang2026lies).
11. **Does the edit code do nothing when it should do nothing?** Test this when the model loads [Dumas (2025)](#dumas2025nnterp).

## What is still open, and our part

Nobody here has a sure way to tell a natural success from an unnatural one when every unit stays in its normal range [Liu and Chen (2026)](#liu_wrong). It is also open why the same direction works in one context and not in another [Shafran and Geva (2026)](#shafran2026actionable).

We do not solve these. We do not claim a new method, and "readable but not used" is not our idea. Our part is a measurement: the swap response followed along a walk, on matched walks, with the wrong-map account tested on the same graphs.

## The hardest questions a reviewer can ask

**"Your swap directions come from a probe. If the swap does nothing, how do you know legality is not used?"** We do not know. We can only say that this readout, at this place, does not drive the choice. The whole-site swap shows whether the site matters at all. Searched directions are the next check. If both also fail, the claim stays small.

**"Your swap works. Is the path natural?"** We have no good answer today. Our distance measure cannot settle it. A test that holds later units to their normal range, run on development graphs, would give a partial answer [Liu and Chen (2026)](#liu_wrong).

**"The effect falls late in the walk. Is that less use?"** Perhaps not. The model may be more certain, less ready to respond, or using turned directions [Shafran and Geva (2026)](#shafran2026actionable). We compare logit effects at equal starting margins. A separate late fit would help, and our plan has it only if the budget allows.

**"Your warning score is only a gradient estimate."** Yes. On an 8B model, such estimates had errors from about 20% to 53% on the strongest parts [Zhang and Wang (2026)](#zhang2026lies). We will report sign agreement and error against real edits. If these are poor, it is a predictor, not a measure of use.

**"Do your tools work on hybrid models?"** Swaps in Qwen3.5 have worked for lookup tasks [Zeng et al. (2026)](4_state_and_hybrids.md#zeng_query), and area 4 has several more studies which patch hybrid models. One small study found the deciding point in the last few layers [Li (2026)](#li2026hybridpatch). We did not find one which tests legality on a walk, and our own tools are not tested yet. Our identity edit and replay test must pass first.

## Read in this order

1. [Belinkov (2022)](#belinkov): what a probe can and cannot say.
2. [Heimersheim and Nanda (2024)](#heimersheim): how to do a swap, with easy examples.
3. [Makelov et al. (2024)](#makelov): how a swap can fool you. Then read the reply [Wu et al. (2024)](#wu_reply).
4. [Fadnavis et al. (2026)](#fadnavis2026angle): the strongest warning for our design.
5. [Liu and Chen (2026)](#liu_wrong): why looking natural is not enough.
6. [Zhang and Wang (2026)](#zhang2026lies): read before touching the warning score.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="fadnavis2026angle"></a>

#### When and How Long? The Readout-Mediator Angle in Temporal Reasoning

Fadnavis et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.29126) · [Consensus](https://consensus.app/papers/details/w:57e2b8aa-9e20-49af-afb0-66077c200774/?utm_source=claude_desktop) · Tests 1, 2, 3 · We read parts of the text · BibTeX key `fadnavis2026angle`

- **Question:** Is the direction a probe reads the same direction the model computes with?
- **What they did:** Models counted days between two dates. The authors trained a probe for the date and, at the same layer, searched for the directions whose removal breaks the answer. Then they measured the angle between the two.
- **What they found:** In Gemma 2 2B (42% correct before any edit), removing the probe directions cost about 1 point: 0.6 points in the main result, and 42% to 41% in the supplement when two directions were removed. Removing the same number of searched directions took accuracy to 4%, and removing four took it to 0%. The angle between the two sets was about 88 degrees, the same as for two random subspaces. The pattern was similar in four models from 1.5B to 9B.
- **For our paper:** Danger. Our swap uses directions taken from the probe. If they are not the directions the model computes with, the swap will do nothing even when the model does use legality. A null swap then means "this readout is not used", not "legality is not used". It also warns us for Test 2, because the gradient was at the random angle to the probe (88.9 degrees).
- **Careful:** In a very large space, any two small subspaces are nearly at right angles, so the angle alone proves little; the removal test matters. Their probe read the input date, not the final answer. Preprint.

<a id="heimersheim"></a>

#### How to use and interpret activation patching

Heimersheim and Nanda (2024, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2404.15255) · [Consensus](https://consensus.app/papers/details/w:001ba762-5689-4634-ba63-c6f7d00a659c/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `heimersheim`

- **Question:** How should a person run activation patching, and what can the result prove?
- **What they did:** A practical guide written from the authors' own experience, with small made-up circuits as examples.
- **What they found:** Copying clean activity into a changed run tests whether that part is enough to bring the behaviour back. Copying the other way tests whether that part is needed. These two are not mirror images. A logit gap can also rise because the edit simply damages the model and pulls down the wrong answer.
- **For our paper:** Method. Read before the first swap. For every swap we should show the two candidates' own probabilities and their total, so that damage does not look like success. Backup parts in the model can also hide a real effect.
- **Careful:** It is advice and toy examples, not a controlled experiment. Results speak only about the prompts that were used.

<a id="makelov"></a>

#### Is This the Subspace You Are Looking for? An Interpretability Illusion for Subspace Activation Patching

Makelov et al. (2024, ICLR, published). [Paper](https://arxiv.org/abs/2311.17030) · [Consensus](https://consensus.app/papers/details/w:2f0c2dd2-16a9-4220-95b6-7539aa2cac93/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `makelov`

- **Question:** If swapping a small subspace changes the answer, does the model really use that subspace?
- **What they did:** A subspace is a small set of directions inside the activity. They built a toy network and then studied two real tasks: finding the right name in a sentence, and recalling facts.
- **What they found:** A swap can work for a wrong reason. It can mix a direction that differs between the two prompts but affects nothing with a sleeping direction that affects the output but normally never changes. Then the edit switches on a route that the model was not using. They also show a success case, and argue that swaps in the residual stream (the main channel that all layers write to) are less prone to this.
- **For our paper:** Danger and method. Our swap is a subspace swap, so a positive result alone is not proof of use. We work in the residual stream, which helps but does not remove the doubt. We need matched random directions and evidence beyond the final answer.
- **Careful:** They do not say that all subspace swaps are wrong. Most of their examples sit inside MLP layers, not in the residual stream.

<a id="belinkov"></a>

#### Probing Classifiers: Promises, Shortcomings, and Advances

Belinkov (2022, Computational Linguistics, published). [Paper](https://arxiv.org/abs/2102.12452) · [Consensus](https://consensus.app/papers/details/w:98d42933-ea0d-43bf-847c-78aae8458aeb/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `belinkov`

- **Question:** What can probing tell us, and where does it fall short?
- **What they did:** A short critical review of probing: training a small classifier on hidden activity to predict a property.
- **What they found:** The criticisms concern four things: which baselines are used, which score is used, which classifier is chosen, and the fact that a probe only shows correlation.
- **For our paper:** Method. This is the clearest reason why our word "held" may rest on a probe but our word "used" may not.
- **Careful:** It is a review from 2022, so the newer work on swaps and edits is not in it.

### Core papers

<a id="cheng2026single"></a>

#### Single-Position Intervention Fails: Distributed Output Templates Drive In-Context Learning

Cheng and Zhang (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.04061) · [Consensus](https://consensus.app/papers/details/w:99914917-95fa-473d-8997-f9fb89a3f72e/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `cheng2026single`

- **Question:** If a probe reads the task perfectly at one position, does replacing that position change the task?
- **What they did:** They gave models a few examples of a task. Then they replaced the activity at one token, or at many tokens together, with activity from another task.
- **What they found:** In Llama-3.2-3B the probe was 100% correct at the example tokens, yet replacing one position moved the task 0% of the time at all 28 layers. Replacing all the example output tokens at layer 8 worked 96% of the time for one pair of similar tasks.
- **For our paper:** Danger. We edit one layer at one token. If legality is spread over earlier mentions of the places, our swap can fail although the model uses it. The whole-site positive control and the registered fallback must be ready. If the whole site also fails, we may only say that this site is not enough.
- **Careful:** The average over 56 pairs was 16.7%. The task is learning from examples, not tracking a state. Preprint.

<a id="grant2026divergent"></a>

#### Addressing divergent representations from causal interventions on neural networks

Grant et al. (2026, ICLR, published). [Paper](https://arxiv.org/abs/2511.04638) · [Consensus](https://consensus.app/papers/details/w:10c3e267-a813-4456-b78e-23a58b525fcd/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `grant2026divergent`

- **Question:** Do our edits create inner states that the model would never reach by itself?
- **What they did:** They compared natural and edited activity for three common methods, and used theory and small examples to ask when the difference is harmless.
- **What they found:** All three methods moved activity away from the natural range. This is harmless when later layers ignore the change. It is harmful when it wakes a hidden path, or when it changes behaviour only in some other context. An extra training term reduced the shift while the edit still worked.
- **For our paper:** Danger. Mixing part of one walk with the rest of another can create such a state, even when both walks are natural. They ask authors to report the shift and to test the edit in different contexts. Our three wordings and two directions help with the second.
- **Careful:** The authors say they have no reliable way to tell harmful shifts from harmless ones. Their examples of harm are small built networks.

<a id="liu_wrong"></a>

#### Right Answer, Wrong Mechanism: Detecting Pernicious Divergence in Causal Interventions

Liu and Chen (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.39243) · [Consensus](https://consensus.app/papers/details/w:33480927-5bff-473c-9493-a4415b6c0230/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `liu_wrong`

- **Question:** Can we tell when an edit gives the right answer through a wrong path?
- **What they did:** They hid extra pathways inside GPT-2 small. The pathways stay silent on every test prompt, so the authors know exactly which edits depend on them. They tested 72 setups and 100,800 edits.
- **What they found:** Measuring how far the edited activity is from natural activity did worse than guessing at catching wrong-path successes (AUROC 0.35 to 0.47, where 0.5 is guessing). A test that holds later units to their normal range caught them with AUROC of at least 0.99, but it fails when every unit stays in its normal range. On one task, DAS sent 90 to 95% of its successes through the planted pathways for three of four families.
- **For our paper:** Danger. Our realism control uses distance from natural activity. This paper says such a distance does not separate good edits from bad ones. We may report the distance, but we must not call it proof of a natural path. A check on later layers, done on development graphs, would be a stronger control.
- **Careful:** Pathways were planted on purpose, in one small model. In the unmodified GPT-2, successful edits showed almost no reliance on units outside their normal range.

<a id="reblitz2026calibrate"></a>

#### Calibrating Interpretability Instruments Before Trusting Their Verdicts

Reblitz-Richardson (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.14754) · [Consensus](https://consensus.app/papers/details/w:35b0bcda-5eda-4b19-87c6-32e1c49e596f/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `reblitz2026calibrate`

- **Question:** How do our measuring tools fail without giving any error message?
- **What they did:** A note which lists six failures seen in one research programme on four open models, with a sign to look for and a protocol to follow.
- **What they found:** The failures include a random baseline that makes every direction look typical, and a swap whose sign becomes chaotic because the outcome is already at its ceiling. The advice: calibrate with a ladder of positive controls, compute the power before spending compute, and say where in the depth the model has already decided.
- **For our paper:** Method. Late in a walk the model may be near certain, so the swap can look random for a simple reason. Before the sealed run we should have a set of positive controls from weak to strong, and a power calculation.
- **Careful:** One author and one programme. The author says outside replication is still needed. Preprint.

<a id="shafran2026actionable"></a>

#### Capacity, Responsiveness and Alignment: What Makes a Latent Structure Actionable

Shafran and Geva (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.06897) · [Consensus](https://consensus.app/papers/details/w:53529745-2c2f-443a-8764-3f3a9eb71564/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `shafran2026actionable`

- **Question:** Why do some directions change the output and others do not?
- **What they did:** They split the effect of a direction into three factors: how sensitive the output is to it (capacity), how ready the context is for the concept (responsiveness), and how well the direction matches the concept in this context (alignment). They tested four model families and 50 concepts.
- **What they found:** All three must be high. Low capacity cut the effect by 84% and low responsiveness by 95%. Low alignment could even reverse it. Which directions work changes from context to context.
- **For our paper:** Danger. If our swap effect falls at late choices, the model may still use legality but be less ready to respond there, or the direction may have turned. This is why we compare at equal starting margins and also try directions fitted on late steps.
- **Careful:** It is about pushing concepts into the output, not about swapping a tracked state. Preprint, abstract only read.

<a id="zhang2026lies"></a>

#### When Attribution Patching Lies: Diagnosis and a Second-Order Correction

Zhang and Wang (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.09899) · [Consensus](https://consensus.app/papers/details/w:3e841b5e-5466-4ca2-94d3-346956ae93f2/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `zhang2026lies`

- **Question:** When can we trust the gradient shortcut for patching, and how can we repair it?
- **What they did:** They split the error of the shortcut into parts, made a score which flags unsafe estimates, and added a correction which uses the curvature of the network. They tested five model families from 124M to 9B parameters.
- **What they found:** Most of the error comes from the layers after the edited place, not from the edited part itself. On Llama-3.1-8B, the error on the five strongest parts was about 20% on two tasks and 53% on factual prompts. Their flag found large errors with AUC 0.70, so it helps but is not perfect.
- **For our paper:** Danger and method. Our warning score is this same first-order estimate, so its size can be badly wrong. Report the sign agreement and the error, and compute their curvature check on development graphs. It needs one more backward pass.
- **Careful:** The single-step correction is not always better. On one setting (Pythia-410M, name task) it raised the error from 22% to 47%, and a many-step version was needed to repair it. Preprint.

<a id="fiotto2025nnsight"></a>

#### NNsight and NDIF: Democratizing Access to Open-Weight Foundation Model Internals

Fiotto-Kaufman et al. (2025, ICLR, published). [Paper](https://arxiv.org/abs/2407.14561) · [Consensus](https://consensus.app/papers/details/w:22bc82d3-fc4b-47d3-b7cb-305dfc1eadb3/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `fiotto2025nnsight`

- **Question:** How can ordinary researchers read and edit the inside of very large models?
- **What they did:** They built NNsight, a PyTorch tool where you write your reads and edits as code, and NDIF, a service that runs such requests on shared GPUs.
- **What they found:** The design separates the experiment from the machine that runs it, so many users can share the same loaded model. They also report speed comparisons with earlier tools.
- **For our paper:** Method. A candidate tool for our hooks. It wraps the original model code, which matters for new hybrid models.
- **Careful:** The text we read does not mention our models. Our own test (an edit that changes nothing must give identical output) is still needed.

<a id="mueller2025mib"></a>

#### MIB: A Mechanistic Interpretability Benchmark

Mueller et al. (2025, ICML, published). [Paper](https://arxiv.org/abs/2504.13151) · [Consensus](https://consensus.app/papers/details/w:793617f2-8ed9-46bd-a6fa-2ed2bd6289c5/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `mueller2025mib`

- **Question:** Which methods really find the parts of a model that matter?
- **What they did:** They built a shared benchmark with two tracks, four tasks and five models. One track finds the important parts and connections. The other finds the directions that carry a named variable.
- **What they found:** For finding parts, attribution patching and learned masks did best. For finding variables, supervised DAS did best, and sparse autoencoder features (automatically learned dictionaries) were not better than plain neurons.
- **For our paper:** Method. It supports a supervised linear search as our second check, and it gives a reason not to spend our budget on sparse autoencoders.
- **Careful:** A high score means the method finds an effect on these tasks. The planted-pathway study (liu_wrong) shows that DAS can also find wrong paths.

<a id="sutter2025nonlinear"></a>

#### The Non-Linear Representation Dilemma: Is Causal Abstraction Enough for Mechanistic Interpretability?

Sutter et al. (2025, NeurIPS, published). [Paper](https://arxiv.org/abs/2507.08802) · [Consensus](https://consensus.app/papers/details/w:8e4116e5-7173-4035-853b-48e2700eba3e/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `sutter2025nonlinear`

- **Question:** If we may use any complicated map, can every network be matched to every algorithm?
- **What they did:** They gave a proof under stated assumptions, and then tried simple and very flexible maps on small networks and on Pythia language models.
- **What they found:** With no limit on the map, any network can be matched to any algorithm. In a test on the name-finding task, flexible maps reached 100% swap success even on language models with random, untrained weights.
- **For our paper:** Method. It supports our choice of a simple linear swap and our rule that the small two-layer probe cannot validate the swapped subspace. If we ever search for directions, the same search should also run on an untrained model.
- **Careful:** It does not say that linear maps are correct. It says we must state our assumption about how information is stored.

<a id="wang2025editing"></a>

#### Does Editing Provide Evidence for Localization?

Wang and Veitch (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2502.11447) · [Consensus](https://consensus.app/papers/details/w:8690d0e6-04fe-4bfe-bdbc-8f6bcf23d81d/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `wang2025editing`

- **Question:** If editing one place changes the behaviour, does the behaviour live there?
- **What they did:** In Alpaca-7B they used probes to find 16 attention heads linked with truthful answers. Then they trained the best possible edit for those heads, and also for randomly chosen heads.
- **What they found:** With a simple edit, the probe-chosen heads looked special. With the best edit, random heads often worked just as well. They also found five single heads that worked as well, and none of these had high probe accuracy.
- **For our paper:** Danger. A successful swap at our layer does not show that legality is kept only there. We should compare with other layers and random directions, and avoid sentences such as "legality lives in layer 12".
- **Careful:** The strongest edits here were trained. Our swap copies a value from a real run and is not trained, so it has less freedom to cheat. One behaviour, one model. Preprint.

<a id="geiger"></a>

#### Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations

Geiger et al. (2024, Conference on Causal Learning and Reasoning (CLeaR), PMLR 236:160-187, published). [Paper](https://arxiv.org/abs/2303.02536) · [Consensus](https://consensus.app/papers/details/w:dac520aa-348f-4068-bf67-aca4e4d4021e/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `geiger`

- **Question:** How can we find where a network keeps a variable, when it is spread over many neurons?
- **What they did:** They introduced distributed alignment search (DAS). It learns a rotation of the activity by gradient descent, so that swapping a few rotated directions acts like changing one named variable.
- **What they found:** On two tasks (equality and word entailment) it found a perfect match with yes/no variables which older neuron-by-neuron methods missed. In the entailment task, the found variable could be broken further into word identity.
- **For our paper:** Method. This is the standard way to search for used directions. Our main directions come from a probe, so a DAS-style search is the natural second check when the probe directions do nothing.
- **Careful:** A found alignment can look perfect and still be made of simpler pieces. The search is trained to succeed, so it needs held-out pairs.

<a id="kramar"></a>

#### AtP*: An efficient and scalable method for localizing LLM behaviour to components

Kramar et al. (2024, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2403.00745) · [Consensus](https://consensus.app/papers/details/w:3308e560-b335-46f5-b5dd-53d92d362763/?utm_source=claude_desktop) · Tests 2 · We read parts of the text · BibTeX key `kramar`

- **Question:** When does the gradient shortcut for patching fail?
- **What they did:** They compared attribution patching (the gradient shortcut) with real patching in Pythia models of different sizes, repaired two failures, and called the result AtP*.
- **What they found:** The shortcut missed important parts in two cases: when attention is saturated (its curve is flat, so the gradient is close to zero), and when a direct and an indirect effect nearly cancel. It still did better than the other fast methods they tried. They suggest checking the top candidates with real patches.
- **For our paper:** Method. A small warning score can mean "no response" or "flat gradient". We must compare the score with real edits on development graphs, separately for early and late choices.
- **Careful:** Their attention repair is for query and key nodes. Our score is taken on the residual stream, so the repair does not carry over directly.

<a id="zhang_patch"></a>

#### Towards Best Practices of Activation Patching in Language Models: Metrics and Methods

Zhang and Nanda (2024, ICLR, published). [Paper](https://arxiv.org/abs/2309.16042) · [Consensus](https://consensus.app/papers/details/w:a9d26465-8e59-4da2-aba3-aa1157cf8ef9/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `zhang_patch`

- **Question:** Does the result of activation patching depend on how you set it up?
- **What they did:** Activation patching means copying a piece of hidden activity from one run into another run and watching the answer. They changed three choices (how the second prompt is made, how the effect is scored, one layer or many layers together) on several known tasks.
- **What they found:** Different choices gave different "important" parts of the model. They recommend a second prompt made by swapping real words instead of adding random noise, and scoring with the logit difference (the gap between the raw scores of two answers) instead of probability. Patching a window of layers together typically gave a peak at least 20% higher than adding up single-layer effects.
- **For our paper:** Method. Our two walks are both natural prompts, which fits their advice. Our main score q is a probability share, so the logit gap must be shown beside it. If we use the multi-layer fallback, the effect belongs to the whole band and not to one layer.
- **Careful:** Their models go only up to 6B parameters, and they patched only in one direction.

<a id="hewitt"></a>

#### Designing and Interpreting Probes with Control Tasks

Hewitt and Liang (2019, EMNLP, published). [Paper](https://arxiv.org/abs/1909.03368) · [Consensus](https://consensus.app/papers/details/w:8fe1ff10-cfb2-4d4a-98d3-fae46c059747/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `hewitt`

- **Question:** Does a good probe show what the model knows, or what the probe itself has learned?
- **What they did:** They made control tasks: each word type gets a random label, so only the probe can learn it by memory. A good probe should do well on the real task and badly on the control. They call this gap selectivity.
- **What they found:** Popular probes on ELMo were not selective. Dropout did not fix this for small neural probes, but other kinds of regularisation did.
- **For our paper:** Method. Our plan has a probe trained on shuffled labels. That is close, but not the same. A true control task would give each place name one fixed random label, to see if the probe memorises names.
- **Careful:** Selectivity tells us about the probe. It does not tell us whether the model uses the information.

<a id="sion2026"></a>

#### Before the Choice: An Evidential Framework for Studying Prospective Representations in Language Models

Sion (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.25170) · [Consensus](https://consensus.app/papers/details/w:256b0907-801c-4708-9a0e-4ff08c49be6a/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `sion2026`

- **Question:** When a probe reads a future or unchosen path, what does that really prove?
- **What they did:** The author lists four kinds of evidence: is it about this alternative, can it be rebuilt from other information, was it computed ahead, and does it cause the choice. Then Gemma 4 31B chose between two actions on small made-up graphs, and a low-rank bilinear probe tried to read the path which was not chosen.
- **What they found:** On the sealed test, fixed in advance, the probe failed: 0.020 against 0.195 for a baseline which used the text and the observed choice (293 pairs). A later check showed why such tests can fool us: if you know the chosen option, you can find the other one by elimination. In matched worlds built to stop this, the reading was 0.521, about chance, although the positive controls passed.
- **For our paper:** Method, and very near to our probe. We also use a bilinear probe on graphs, before the choice. It gives us a strong reason for a baseline made from the text and the model's own choice, because legality can be guessed from the coming answer (see D-020). Left for us: every causal part. This paper did no swap and no early against late test.
- **Careful:** One model, one task family, one author. The matched-world test was exploratory and had no new sealed test. The author says that the result does not prove that such representations are absent. We read parts of the text. Preprint.

<a id="sclar2024format"></a>

#### Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design or: How I learned to start worrying about prompt formatting

Sclar et al. (2024, ICLR, published). [Paper](https://arxiv.org/abs/2310.11324) · [Consensus](https://consensus.app/papers/details/w:6faf9770-ccfd-4e6d-b822-20ac730b1ec2/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `sclar2024format`

- **Question:** How much does the result change when only the format of the prompt changes?
- **What they did:** They tried many prompt formats with the same meaning on several open models.
- **What they found:** The accuracy differed by up to 76 points with LLaMA-2-13B. A format which is good for one model is only weakly good for another.
- **For our paper:** It is the reason why we test eight wordings, choose strong and weak for each model, and never say that wording sensitivity is our discovery.
- **Careful:** They measure only the output. They do not look inside the model.

### Go deeper

<a id="kutluozen2026linear"></a>

#### Is a Linear Probe Evidence of a Linear Representation?

Kutluozen et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.22655) · [Consensus](https://consensus.app/papers/details/w:3edcd623-f3ec-4497-b8f4-7d8a4a1450a8/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `kutluozen2026linear`

- **Question:** Does a good linear probe prove that the model stores the thing as a straight direction?
- **What they did:** They used theory and image models, and proposed three extra checks: predicting activity back from the variable, checking how concentrated the signal is, and testing on data unlike the training data.
- **What they found:** Any rich enough set of features, even a random one, allows a good linear readout. Training gave more structure than random features, but much less than a true linear world model.
- **For our paper:** Danger for the word "held". A probe on an untrained copy of the model would be a useful baseline. Our unseen names and held-out graph type are a form of the third check.
- **Careful:** Image models, not language models. Preprint.

<a id="li2026hybridpatch"></a>

#### Where the Answer Is Born: Causal Interventions on the Information Trajectory of a Quantized Hybrid Language Model

Li (2026, Research Square, preprint, not peer reviewed). [Paper](https://doi.org/10.21203/rs.3.rs-11201314/v1) · [Consensus](https://consensus.app/papers/details/w:97207bba-c0d9-49af-963e-74cb617b20ca/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `li2026hybridpatch`

- **Question:** Where does the answer appear inside a model that mixes recurrence and attention?
- **What they did:** They patched activity in both directions and switched off blocks and memory parts in a compressed hybrid model (Gated DeltaNet with attention), at 0.8B and 27B parameters.
- **What they found:** Information was spread and repeated through the recurrent part. The point that decides the answer appeared only in the last few layers. Long-range links were mostly handled by attention.
- **For our paper:** Method and danger. It patches a hybrid model, like our Qwen3.5 and Olmo Hybrid runs. A middle layer may be too early in such models, so the site must be chosen separately for each model on development graphs.
- **Careful:** One author, a preprint, single-token short tasks and a small test set. The paper itself says that it cannot be generalised to all models.

<a id="mishra2026nonsurj"></a>

#### Steered LLM Activations are Non-Surjective

Mishra et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.09839) · [Consensus](https://consensus.app/papers/details/w:673c4646-d28d-4080-a7e8-36a8ca2f327b/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `mishra2026nonsurj`

- **Question:** Can any text prompt produce the same inner state that steering produces?
- **What they did:** They gave a proof under practical assumptions and tested three widely used language models.
- **What they found:** Almost surely no prompt gives the same inner state. Steering takes the activity out of the set of states that real text can reach.
- **For our paper:** Danger. It is one more reason not to say that an edited run shows what the model would do on real text. The proof is for added vectors. A partial swap is a different edit, but the same question applies to us.
- **Careful:** Being unreachable by text does not by itself make an edit misleading. Preprint.

<a id="venkatesh2026nonident"></a>

#### On the Non-Identifiability of Steering Vectors in Large Language Models

Venkatesh and Kurapath (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2602.06801) · [Consensus](https://consensus.app/papers/details/w:74c81046-fef0-49f1-8899-981b7b740781/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `venkatesh2026nonident`

- **Question:** If a direction changes behaviour, is it the only direction that could do so?
- **What they did:** They gave a theoretical argument for edits at a single layer, and compared steering vectors with versions changed at right angles.
- **What they found:** Many different vectors gave nearly the same behaviour. So behaviour alone cannot tell which direction is the true one.
- **For our paper:** Danger. A successful swap shows that our directions are enough to move the choice in this setting. It does not show that they are the one true code for legality. Use "a legality readout", not "the legality direction".
- **Careful:** It is about added vectors and traits, not exchanged states. Preprint.

<a id="dumas2025nnterp"></a>

#### nnterp: A Standardized Interface for Mechanistic Interpretability of Transformers

Dumas (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2511.14465) · [Consensus](https://consensus.app/papers/details/w:c0744524-c4dc-4d26-8afd-ec3866ee2f2c/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `dumas2025nnterp`

- **Question:** Can we write one piece of editing code that works on many models?
- **What they did:** A light wrapper on NNsight which gives the same names to layers and parts in different models, and runs checks when a model is loaded.
- **What they found:** It covers more than 50 model variants from 16 families. Its checks caught a change in the Hugging Face transformers 4.54 library. It warns that tools which rewrite the model can bring small number differences.
- **For our paper:** Method. The idea to copy is the check at load time: test shapes and test that an edit does what it should. Also freeze the library version.
- **Careful:** The text we read does not say if Qwen3.5, Gemma 4 or Olmo Hybrid are covered. Preprint.

<a id="huang2025counting"></a>

#### Causality ≠ Decodability, and Vice Versa: Lessons from Interpreting Counting ViTs

Huang and Chang (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2510.09794) · [Consensus](https://consensus.app/papers/details/w:968c3ef0-2a8b-4c08-8641-cacd30ae2f47/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `huang2025counting`

- **Question:** Do the readable parts and the used parts of a model sit in the same place?
- **What they did:** They trained probes and also ran activation patching on image models that count objects.
- **What they found:** Object tokens in the middle layers had a strong effect but were hard to read. Object tokens in the last layer were easy to read but had no effect.
- **For our paper:** Danger. The error can go both ways. A weak probe does not prove that legality is unused, and the layer with the best probe may be the wrong layer to swap. Choose the site with a swap on development graphs, not only with probe accuracy.
- **Careful:** Image models trained for one counting task. Preprint.

<a id="wu2025axbench"></a>

#### AxBench: Steering LLMs? Even Simple Baselines Outperform Sparse Autoencoders

Wu et al. (2025, ICML, published). [Paper](https://arxiv.org/abs/2501.17148) · [Consensus](https://consensus.app/papers/details/w:42f0c31d-69f4-488e-a728-761c05054b02/?utm_source=claude_desktop) · Tests 1, 3 · We read parts of the text · BibTeX key `wu2025axbench`

- **Question:** How good is steering when it is compared with simple baselines?
- **What they did:** They built a large benchmark for steering a model and for detecting concepts, on Gemma-2-2B and 9B.
- **What they found:** For steering, plain prompting beat every other method, and finetuning came second. For detecting concepts, simple methods such as the difference of averages did best.
- **For our paper:** Method. It tells us to compare with cheap baselines. In Test 3 a prompted guard may be hard to beat, and this is fine to report.
- **Careful:** It measures practical control, not whether the model naturally uses a direction.

<a id="park2024linear"></a>

#### The Linear Representation Hypothesis and the Geometry of Large Language Models

Park et al. (2024, ICML, published). [Paper](https://arxiv.org/abs/2311.03658) · [Consensus](https://consensus.app/papers/details/w:6698bcb2-87b0-40f7-b39c-9d4519924cb5/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `park2024linear`

- **Question:** What does it mean to say that a concept is a direction inside a model?
- **What they did:** They gave exact definitions using pairs of texts that differ in one concept, and tested the ideas in LLaMA-2.
- **What they found:** One definition connects to probing and another connects to steering. Under a special way of measuring angles they become one picture. The choice of this measure matters.
- **For our paper:** Method. It suggests that reading and editing agree only when angles are measured in the right way. Our swap uses ordinary projection, and we should state this choice.
- **Careful:** It studies concepts which can be shown by word pairs. Legality on a graph is a relation, not a simple word concept.

<a id="syed"></a>

#### Attribution Patching Outperforms Automated Circuit Discovery

Syed et al. (2024, BlackboxNLP, published). [Paper](https://arxiv.org/abs/2310.10348) · [Consensus](https://consensus.app/papers/details/w:e247d270-4864-45e0-92b3-ef099fc9586d/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `syed`

- **Question:** Can a gradient replace thousands of separate patching runs?
- **What they did:** They estimated the effect of patching each connection with a straight-line (gradient) approximation, using two forward passes and one backward pass, and removed the least important connections.
- **What they found:** Averaged over all tasks, this recovered known circuits better than the other automatic methods they compared.
- **For our paper:** Method. The warning score of Test 2 uses the same idea: one backward pass estimates what an edit would do.
- **Careful:** Finding the right connections is easier than getting the exact size of each effect. The abstract says the paper also studies limitations.

<a id="tan2024steering"></a>

#### Analysing the Generalisation and Reliability of Steering Vectors

Tan et al. (2024, NeurIPS, published). [Paper](https://arxiv.org/abs/2407.12404) · [Consensus](https://consensus.app/papers/details/w:a670f10e-370c-467c-b081-9fd9cf49b943/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `tan2024steering`

- **Question:** Do steering vectors work reliably on every input?
- **What they did:** A steering vector is a direction added to the activity to push behaviour. They measured its effect input by input, and also under changed prompts.
- **What they found:** The effect varied a lot from one input to another, and hidden biases explained part of it. Many vectors still worked under new prompts, but for several concepts small prompt changes broke them.
- **For our paper:** Method. An average can hide pairs that move the wrong way. We should show the spread over graphs and the share of pairs with the wrong sign, not only the mean.
- **Careful:** Steering adds the same vector everywhere. Our swap copies a value from a matched run.

<a id="wu_reply"></a>

#### A Reply to Makelov et al. (2023)'s "Interpretability Illusion" Arguments

Wu et al. (2024, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2401.12631) · [Consensus](https://consensus.app/papers/details/w:c6f37cd6-b754-4a30-8f90-4b80339885a9/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `wu_reply`

- **Question:** Are the "illusions" of Makelov and colleagues really illusions?
- **What they did:** They worked again through the toy example and the experiments of that paper, and added results on the name-finding task in GPT-2.
- **What they found:** By the first paper's own test, even a direction which everybody accepts as correct can be called an illusion. In the toy example the part that should carry the whole effect kept only 20% of it. They say such geometry is normal in networks, and that the practical cases come from how training and testing were done.
- **For our paper:** Method. We should not reject a swap only because it touches directions that later layers ignore. Cite this paper together with makelov, so that the reader sees both sides.
- **Careful:** Several authors created the method under criticism (DAS). It is a commentary, and it still calls the criticism valuable.

<a id="geiger2023abstraction"></a>

#### Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability

Geiger et al. (2023, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2301.04709) · [Consensus](https://consensus.app/papers/details/w:a2e4229e-43f8-4273-862e-37706c962a53/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `geiger2023abstraction`

- **Question:** What does it mean to say that a network carries out a simple algorithm?
- **What they did:** A theory paper. It defines when a simple cause-and-effect story is a faithful summary of a complex network.
- **What they found:** It puts patching, probing by removal, steering, DAS and sparse autoencoders into one shared language.
- **For our paper:** Method. It gives exact words for our claim. "Legality is used" means: changing the inner value has the same effect that the rule predicts.
- **Careful:** It is heavy mathematics. The theory allows partial (graded) faithfulness, so use is not a plain yes or no.

<a id="lasri2022usage"></a>

#### Probing for the Usage of Grammatical Number

Lasri et al. (2022, ACL, published). [Paper](https://doi.org/10.18653/v1/2022.acl-long.603) · [Consensus](https://consensus.app/papers/details/w:0e6b73b7-28d8-4646-85bd-220982ffe6a0/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `lasri2022usage`

- **Question:** Can we find the encoding that a model really uses, not only one that a probe can read?
- **What they did:** They chose a behaviour that needs grammatical number, removed the number information from BERT's inner activity, and checked whether the behaviour got worse.
- **What they found:** BERT relied on a linear encoding of number, with separate encodings for nouns and for verbs. They also located the layers where the information passes from a noun to its verb.
- **For our paper:** Method. It is a clear model of a usage test: pick a task which cannot be solved without the property. Also, one property can have two encodings, so our legality directions may differ between early and late choices.
- **Careful:** It removes information. We exchange information. The two kinds of evidence are not the same.

### Also important here, with the card on another page

- [Ravichander et al. (2021)](1_held_or_used.md#ravichander2021): Probing the Probing Paradigm: Does Probing Accuracy Entail Task Relevance?
- [Shih et al. (2026)](1_held_or_used.md#shih2026): When Does Activation Steering Change What a Model Computes From?
- [Sharma et al. (2026)](1_held_or_used.md#sharma2026): Dissociating Decodability and Causal Use in Bracket-Sequence Transformers
- [Yang et al. (2026)](1_held_or_used.md#yang2026lexical): Shared Lexical Task Representations Explain Behavioral Variability In LLMs
