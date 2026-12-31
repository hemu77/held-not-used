# 1. Held or used?

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

## What this area is about

You know that the shop on your street is closed on Mondays. If someone asks, you say it at once. Still, one Monday you walk there with your bag. The fact was in your head. It did not reach your feet.

This area asks if language models do the same. Two words matter. **Held** means that a small detector, called a probe, can read a fact from the model's hidden activity. **Used** means that when we change that fact inside, the choice changes with it. To test use, researchers do a **swap**, also called patching: they take activity from one run and put it into another.

The model may hold a fact and act against it. Papers call this a belief-action gap, a knowledge-action gap, or "represented but not used".

## The story so far

**First belief: readable means used.** Early probe studies found many facts inside models. In 2021, [Ravichander et al. (2021)](#ravichander2021) showed that models can encode facts which their task does not need. A good probe score is not proof of use.

**Second step: the gap appears in answers.** Probes sometimes beat the model's own answers. [Liu et al. (2023)](#liu2023dissonance) gave a sober reason: in many cases the probe is only better calibrated, which means its confidence fits reality better. Later work tried to repair the gap. In medical triage, a probe separated dangerous cases very well, but the best targeted edit fixed at most 19 of 79 missed dangers [Basu et al. (2026)](#basu2026).

**Third step, 2026: the gap appears in agents.** An agent is a model that acts step by step. [Sobotka et al. (2026)](#sobotka2026) found it in games, [Okcu et al. (2026)](#okcu) in grid worlds, and [Luo et al. (2026)](#luo) for the value of actions. [Chen et al. (2026)](#chen_block) found it for safety: moving the judgement moves the action much less. So the gap itself is known. We did not discover it.

**Fourth step: where in the network?** Reading and using can happen at different depths. One paper reads a fact best in early layers, but patching there does almost nothing [Okamoto and Sarti (2026)](#okamoto2026). In a coding agent, the decision to stop can be changed only in late layers [Vicentino (2026)](#vicentino2026).

**Fifth step: what happens over time?** This is the step nearest to us.

- [Mehta and Datta (2026)](#mehta2026plans) keeps the actions fixed and removes the plan from the history. The effect of the plan on hidden activity falls 4.1 times from the first later action to the second, in one large Llama model.
- [Dongre et al. (2026)](#dongre2026) follows 50-turn chats. Some models fail while goal information is still readable, and patching the hidden state gives no detectable effect.
- [Pereira and Zuidema (2026)](#pereira2026) follows the puzzle state while the model writes. The state becomes hard to read when the model commits to its answer, and partly comes back in another form while the moves are written. So a probe fitted at one point can miss it. Pushing the early state back helps one of the two models.
- [Zhang et al. (2026)](#zhang2026cma) takes robot policies, gives them two pasts with the same present, and swaps the memory at early and late events.

## Where people disagree

**Is the fact lost, or only ignored?** [Pereira and Zuidema (2026)](#pereira2026) says that the state becomes hard to read, or changes its form. [Okcu et al. (2026)](#okcu) and [Luo et al. (2026)](#luo) say that it is often present but weakly tied to action. Both can be true in different tasks. [Haraguchi et al. (2026)](#haraguchi2026) adds a middle answer: the right item stays readable, but its lead over the next item becomes thin, and behaviour follows that lead.

**Is a failed edit proof of no use?** No. In [Luo et al. (2026)](#luo), pushing along the probe direction did little, but a better learned edit worked. In [Brodjian et al. (2026)](#brodjian), how well a state can be read did not predict which edit works. In [Sharma et al. (2026)](#sharma2026), blocking attention mattered much more than removing the readable part of hidden activity.

**Is a successful edit proof of use?** Also no. [Makelov et al. (2024)](3_probes_and_swaps.md#makelov) shows that a swap can work through a path which the model normally does not use. [Shih et al. (2026)](#shih2026) gives a test for this: does the next step follow the rule from the new state?

## What is still open, and our part

In our searches we did not find one paper which does all of this together in language models: read a named state at each move, swap it between two walks with the same map, place and length, compare early with late moves at equal lag, and test the wrong-map story on the same graphs. That combination is our Test 1. We search by meaning, so we can miss papers. Repeat the search in the week before submission.

We must not write "first to show held but not used". We must not write "first to follow it over time" or "first to swap matched histories". Those sentences are false after [Luo et al. (2026)](#luo), [Mehta and Datta (2026)](#mehta2026plans) and [Zhang et al. (2026)](#zhang2026cma).

## The hardest questions a reviewer can ask

**1. "The robot paper already swaps matched pasts, early and late. What is new?"** Honest answer: the design idea is close. They replace the whole memory store of a robot policy. We swap a small, named part of the activity of a language model, we read the same state at the same step, and we match lag. If our whole-site swap falls together with the small swap, our story becomes much weaker.

**2. "Maybe the state is lost, not ignored."** Our plan demands that readability stays within 0.05 between early and late. But accuracy can stay flat while the margin shrinks, as in [Haraguchi et al. (2026)](#haraguchi2026). Today we have no full answer. Reporting the probe margin at every choice would give one.

**3. "Maybe you swapped the wrong directions, or the wrong layer."** This is a real risk. We choose the site by effect on practice maps, keep a whole-site control in both windows, and use a multi-layer band if one layer fails. Late-fitted directions are planned only if the budget allows. Without them, we cannot fully exclude that the code moved.

**4. "Maybe late moves only look at the old text less."** [Dongre et al. (2026)](#dongre2026) makes this serious. Equal lag helps, because the blocked node is equally far back in steps. The start of the prompt, where the map is, is still farther away at late moves. Logging attention to the map and to earlier visits would help. For hybrid models, which also have recurrent layers, this is harder.

**5. "Maybe the late choice is only more confident, so the same push moves it less."** Our plan compares logits, the raw scores before probability, at similar starting margins. If only probability falls, we must not claim lower sensitivity.

## Read in this order

1. [Ravichander et al. (2021)](#ravichander2021): why reading is not using. Everything else stands on this.
2. [Luo et al. (2026)](#luo): almost our title, and a lesson about weak edits.
3. [Okcu et al. (2026)](#okcu): the gap inside grid-world agents.
4. [Pereira and Zuidema (2026)](#pereira2026): the best rival story, that the state is lost.
5. [Zhang et al. (2026)](#zhang2026cma): the nearest design to our matched walks.
6. [Haraguchi et al. (2026)](#haraguchi2026): December 2026, and the reason to report margins.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="luo"></a>

#### Represented but Not Used: Value-Policy Dissociation in LLM Agents

Luo et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.10457) · [Consensus](https://consensus.app/papers/details/w:943586d0-7cdd-47aa-8d0c-5e3bb72a8d72/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `luo`

- **Question:** Do agents hold the value of each action inside, and does that value decide what they do?
- **What they did:** They read action values from the hidden states of Qwen2.5-7B, Qwen2.5-32B and GPT-OSS-20B in a grid world and in a simulated web shop. They compared pushing along the probe direction with a transformation learned from natural changes in hidden state.
- **What they found:** Relative values can be read even where the model prefers a worse action. Pushing along the probe direction had limited and inconsistent effects. The learned natural transformation moved preferences more consistently, mainly at later layers.
- **For our paper:** Danger, and a method warning. The title is almost ours. The bigger point is that a weak probe-direction edit does not prove the information is unused, because a better edit worked. Our swap uses probe-derived directions, so we need the whole-site swap as a positive control in both windows.
- **Careful:** This is about action value, not about which moves are legal, and the abstract reports no early against late comparison.

<a id="okcu"></a>

#### The belief-action gap in language model agents

Okcu et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.17444) · [Consensus](https://consensus.app/papers/details/w:f2cbfec1-d6b4-454c-a7ec-ec950217a55d/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `okcu`

- **Question:** When an agent in a grid world fails, did it not know the state, or did it not act on what it knew?
- **What they did:** They measured the agent's beliefs by asking it and by reading its activity, and estimated how it values each action. They followed its action preference while it reasoned. They also moved reasoning text from one decision into another, and edited activity inside a window of the reasoning.
- **What they found:** State and value information is often represented more reliably than behaviour shows. Preferences sharpen around a commitment point, a moment where the choice becomes firm. Moved reasoning text carried its action with it, but the tested activity edits gave only limited control.
- **For our paper:** Danger for the general idea. The belief-action gap is already named and measured in grid agents, so we must never present it as ours. They follow time inside one decision. We compare different moves of one walk.
- **Careful:** The authors say their measurements do not by themselves identify the cause of each failure. The weak edits are for the edits they tried, not for all edits.

<a id="pereira2026"></a>

#### Transformers Struggle to Use Their Emergent World Models: Revisiting the Tower of Hanoi, and the Illusion of Thinking

Pereira and Zuidema (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.07077) · [Consensus](https://consensus.app/papers/details/w:47ee89c3-228a-407f-8273-421faa878b13/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `pereira2026`

- **Question:** Why do reasoning models fail at the Tower of Hanoi puzzle, when they understand the starting position?
- **What they did:** They probed the puzzle state in small models trained from scratch and in Qwen3.6-27B and DeepSeek-R1-Distill-Qwen-32B, at several stages of writing the answer. Then, at every generated token, they pushed the activity back towards the clean representation of the current board.
- **What they found:** Both large models hold the state almost perfectly at the end of the prompt. It becomes hard to read at the point where the model commits to an answer, and partly returns in another form while moves are written. Pushing it back fixed 26 of 48 failed problems for Qwen, but only 6 of 72 for DeepSeek.
- **For our paper:** The most direct rival story. They say the model loses the state. We say it keeps the state and uses it less. If our readability falls between early and late moves, their story fits better and H1 fails. The strongest danger to our story. It says the map fades, so the failure is 'not held any more' and not 'held but not used'. It also already follows a state representation along a plan. If our late legality reading drops, we must report their explanation and not ours.
- **Careful:** One puzzle with four discs, and several figures use a single random seed. The state came back in a different form, so a probe fitted at one position can miss a state which is still there.

<a id="ravichander2021"></a>

#### Probing the Probing Paradigm: Does Probing Accuracy Entail Task Relevance?

Ravichander et al. (2021, EACL, published). [Paper](https://doi.org/10.18653/v1/2021.eacl-main.295) · [Consensus](https://consensus.app/papers/details/w:4e6387a9-72ef-40ee-9932-65db37334e84/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `ravichander2021`

- **Question:** If a probe can read a fact from a model, does the model need that fact for its task?
- **What they did:** They probed models trained on a sentence-pair reasoning task, and made artificial tasks where the probed fact was only random noise.
- **What they found:** Models can encode facts that their task does not need. Probes read such facts well above chance even when they were noise in the data.
- **For our paper:** The older root of our whole question. It is the reason why we never call something used from a probe alone. Support. It is an early and clean example of "readable, not needed". Our text-only baseline matters for the same reason: visited places are already written in the prompt.
- **Careful:** It does not say that probes are wrong. It says that a probe score alone does not show use.

### Core papers

<a id="arghal"></a>

#### A Behavioural and Representational Evaluation of Goal-Directedness in Language Model Agents

Arghal et al. (2026, ICML, published). [Paper](https://arxiv.org/abs/2602.08964) · [Consensus](https://consensus.app/papers/details/w:16eb3d1a-64dc-4d98-b390-0a5a35c539d8/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `arghal`

- **Question:** Can we tell what an agent wants by combining its behaviour with what we read inside it?
- **What they did:** GPT-OSS-20B walked in fully visible 2D grids. They trained probes to rebuild its map of the grid, before and after it reasons, and compared its moves with the best moves on the real grid and on the decoded grid. In Appendix F they also swapped activity between pairs of worlds in which the agent or the goal had moved.
- **What they found:** The model holds a coarse map, and its actions broadly agree with that map. After reasoning, overall probe accuracy fell from 75% to 60%. A substantial part of the failures fits an inaccurate inner map, mainly in small and medium grids with few obstacles. In Appendix F, swapping one layer at a time never changed the action (0 of 456 runs), but swapping all layers together always did.
- **For our paper:** Closest earlier work on maps and walking, and support for the wrong-map account which we must test. Reading fell after reasoning here, so held is not guaranteed in our task either.
- **Careful:** The single-layer swaps were tried only at layers 7, 15 and 23, and only on small grids. The appendix is on arXiv but not in the Consensus copy. The PMLR page writes the second author as Phoebe Chen, arXiv and the ICML slides write Fade Chen: check before printing.

<a id="basu2026"></a>

#### Interpretability without Actionability: Mechanistic Intervention Methods Fail to Correct Clinical Triage Errors in Language Models

Basu et al. (2026, SSRN Electronic Journal, preprint, not peer reviewed). [Paper](https://doi.org/10.2139/ssrn.6437137) · [Consensus](https://consensus.app/papers/details/w:d49b72a7-0d74-43ae-b36d-9a1b1498b35b/?utm_source=claude_desktop) · Tests 1, 3 · We read parts of the text · BibTeX key `basu2026`

- **Question:** If a medical model knows inside that a case is dangerous, can we make it say so?
- **What they did:** They tried four ways of editing two models on 400 cases labelled by doctors.
- **What they found:** A linear probe separated dangerous from safe cases with a discrimination of 98.2%, while the models caught 35% and 45% of the dangers. The best targeted edit fixed at most 19 of 79 missed dangers, and it also spoiled 4 of 65 correct ones.
- **For our paper:** Support for Test 3 using a reading as an outside alarm, not as an edit. It also uses the exact phrase 'knowledge-action gap', so that phrase is taken.
- **Careful:** Failure of four editing methods does not prove that no edit can work. One question per case, no trajectory.

<a id="brodjian"></a>

#### When Generative Models Act as Simulators

Brodjian et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.12847) · [Consensus](https://consensus.app/papers/details/w:e4daf3a7-c0b1-45f7-921d-956d2d9f8b87/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `brodjian`

- **Question:** If we change the state inside a generative model, does its next output change as if we had changed the real world?
- **What they did:** They tried two ways of editing: steer along probes, or learn a direct map from the simulator state to the model's hidden state. They tested both in Othello and in a world of moving discs.
- **What they found:** Which way works depends strongly on the environment, and how well the state can be read does not predict it. The direct map can succeed even when steering along probes fails.
- **For our paper:** Method warning. If our probe-direction swap fails, a reviewer can say that we used the wrong edit. The whole-site swap and the late-fitted directions are our answer.
- **Careful:** The Consensus text for this paper was not available. This record rests on search snippets of the arXiv page and PDF, so open the paper before quoting it.

<a id="chen_block"></a>

#### Says Block, Still Acts: Why LLM Safety Judgments Fail to Govern Action in LLM Agents

Chen et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.35870) · [Consensus](https://consensus.app/papers/details/w:a8329b5b-0088-4bc2-ab69-f60fda805f5f/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `chen_block`

- **Question:** If a model correctly judges that an action should be blocked, why can it still prefer to take it?
- **What they did:** In three open-weight models they checked whether safety information can still be read at the action step. Then they compared edits which shift the judgement with edits which shift the action directly.
- **What they found:** Safety information is still readable at the action step, so it is not simply lost. Edits that strongly move the judgement move the action much less than edits made on the action side. The two sets of control directions overlap only partly.
- **For our paper:** Support and danger for Test 3. It supports reading the state from outside instead of trusting the agent to obey its own judgement. It also means that the held-against-used split inside agents, for safety, is already published as a preprint.
- **Careful:** It studies whether an action is judged unsafe. Our security case is different: the action is permitted, but the fact behind it is false.

<a id="dokme"></a>

#### Lost with a Map: Conversational State and Behavioral Reliability in Language Models

Dokme and Heck (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.33883) · [Consensus](https://consensus.app/papers/details/w:a1cfca59-9867-46a8-9b72-b3eca0bc4e07/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `dokme`

- **Question:** How do chat models store the state of a conversation, and does that state decide the action?
- **What they did:** They studied eight instruction-tuned models on two booking-style dialogue datasets, MultiWOZ and SGD. They read which topics and slots are active, edited old and new values, and built a controller which corrects the action using the readings.
- **What they found:** Which slots are active is readable just before the action. After a user changes a value, both the old and the new value stay readable and both still influence the action. Some query failures are failures to apply a constraint that was otherwise supported. The controller raised exact-query accuracy from .318 to .621 on held-out MultiWOZ across five models.
- **For our paper:** Support, plus a confound to control. An old value which keeps acting is close to our visited-node problem: the walk contains old positions. It also shows that a state readout can help a controller, which is the hope of Test 3.
- **Careful:** It finds three kinds of failure, not one. Only one of them is the failure to use supported state.

<a id="dongre2026"></a>

#### When Attention Closes: How LLMs Lose the Thread in Multi-Turn Interaction

Dongre et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.12922) · [Consensus](https://consensus.app/papers/details/w:0602df15-5ded-458f-92e8-e6c98dfcfc09/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `dongre2026`

- **Question:** Why do models forget the rules of a conversation after many turns?
- **What they did:** They measured how much attention goes back to the goal words, turn by turn, and trained probes on the hidden state to predict whether recall will succeed. In Mistral they also cut the attention path by force, and tried patching the hidden state in failed cases.
- **What they found:** Some models fail although goal information can still be read. Cutting attention in Mistral dropped recall from near perfect to 11% on a 20-fact task. Patching at the best probe layer, or over 11 layers, gave no detectable fact-specific effect in 30 pairs.
- **For our paper:** Danger. It already joins turns, readable information and a failed patch. It also gives a rival cause: later moves may respond less because attention to the early text is weaker. We should log attention to earlier mentions at every choice.
- **Careful:** Their probe predicts success or failure, not the content of the state. The authors say their probe claims are about encoding, not causal use. A null from 30 pairs is weak evidence.

<a id="haraguchi2026"></a>

#### Identifiable but Not Followed: History-Based Source Reliance in LLM Agents

Haraguchi et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.28206) · [Consensus](https://consensus.app/papers/details/w:b2cb9cc6-cb18-4dc2-85e6-f601db99ed37/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `haraguchi2026`

- **Question:** Can an agent learn from history which source is reliable, and then follow it?
- **What they did:** Sources make claims and later facts show who was right. They changed the number of sources, the number of revealed results and the delay. They read the best source from inside and used patching to study failures.
- **What they found:** More sources made the model follow the best source less, although the best source could still be identified inside. What fell together with behaviour was the margin, meaning how far the best source stood above the next one. A delay barely mattered.
- **For our paper:** Danger, very recent. A probe can keep the right answer while the margin gets thinner, and the thin margin explains the behaviour. Balanced accuracy alone will miss this. We should report the legal-minus-illegal probe margin at every choice.
- **Careful:** The conditions change load and delay, not the position inside one walk. The oracle-targeted fix worked partly in Qwen2.5-7B and not in gemma-4 31B.

<a id="karim2026"></a>

#### Attention Deficits in Language Models: Causal Explanations for Procedural Hallucinations

Karim et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2602.19239) · [Consensus](https://consensus.app/papers/details/w:73a46fca-5500-4ef5-869e-9f930041c656/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `karim2026`

- **Question:** Why does a model report a wrong value just after it computed the right one?
- **What they did:** They made long-context tasks where a name must be linked to its value. They split errors into two kinds: not answering at all, and choosing the wrong candidate. They probed the last layer on the wrong answers.
- **What they found:** In the hard setting most errors were wrong candidates, often because of a pull towards recent items. On those errors a probe found the right value 74% of the time against 2% for the comparison, on Qwen2.5-3B. Repeating the true link near the question almost removed the errors.
- **For our paper:** Danger for our wording and support for our lag control. It defines 'present but not used' with a formula, and it shows distance and recency at work. Equal lags in our pairs are needed for exactly this reason.
- **Careful:** The measure is at the final answer of one question, across different distances. It is not one walk followed move by move.

<a id="li2026reading"></a>

#### Reading Right, Acting Wrong: Diagnosing Decision Failures of System One Models in Agent Loops

Li et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.18579) · [Consensus](https://consensus.app/papers/details/w:2501231c-6b5f-4bdd-a21f-d1e287bf39e7/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `li2026reading`

- **Question:** When a fast agent picks a wrong action, did it misread the situation or read it well and still choose badly?
- **What they did:** They paired every next-action question with simple fact questions about the same state, for seventeen fast systems and one reasoning model.
- **What they found:** Most wrong actions came after correct reading. The more accurate the system, the larger the share of its errors of this kind. When code combined the model's own correct facts, the failure was repaired.
- **For our paper:** Support from behaviour alone, and a cheap check for us: ask the model directly whether a node is legal, and compare with its move.
- **Careful:** There is no look inside the model. The facts are asked in separate questions, so knowing them there does not prove they were active during the action.

<a id="mehta2026plans"></a>

#### Plans Fade Fast: Why Context Management Is Load-Bearing for LLM Agents

Mehta and Datta (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.22953) · [Consensus](https://consensus.app/papers/details/w:7cc65e44-ef5d-4615-acd7-9013a6f0c51a/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `mehta2026plans`

- **Question:** After an agent writes a plan, for how many steps does that plan still change its inner activity?
- **What they did:** They kept the same actions and observations, and ran the model with and without the plan in its history. At every later action they measured how different the hidden states were.
- **What they found:** On Llama-3.1-70B in ALFWorld, a text household game, the difference fell 4.1 times from the first action after the plan to the second. An 8B model fell 5.6 times. Qwen3 did not show the same timing.
- **For our paper:** Danger to the words 'tracked along a trajectory'. They already have a step-by-step curve of how much an earlier part of history matters inside. It measures a change in activity. We measure a change in the next choice, for a named state, with equal lag.
- **Careful:** The authors list confounds: the two histories differ in length and position, and their probe can partly read the step number. Our matched walks remove the length problem, but we must still test for step-number leakage.

<a id="okamoto2026"></a>

#### Encoded Early, Used Late: Where Transformers Begin to Act on an Inferred Partner's Expertise

Okamoto and Sarti (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.07139) · [Consensus](https://consensus.app/papers/details/w:7a77ae62-15d2-4dde-b539-34ca555dedc1/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `okamoto2026`

- **Question:** In which layer can we read how expert the other person is, and in which layer does it start to matter?
- **What they did:** They used multi-turn research chats with partners of four expertise levels. They moved the expertise difference from one run to another at different layers of one model.
- **What they found:** Expertise is best read in early layers and falls near chance before the middle. Patching at the best reading layer barely changed a late readout. Patching after the middle passed through almost fully.
- **For our paper:** Method warning. The best layer for reading may be the worst layer for swapping. Choose our swap site by causal effect on practice maps, not by probe score.
- **Careful:** Late in this title means late in the layers, not late in the conversation. The output they watch is a readout at a late layer. One model and an artificial dataset.

<a id="shih2026"></a>

#### When Does Activation Steering Change What a Model Computes From?

Shih et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.29522) · [Consensus](https://consensus.app/papers/details/w:db64c0ef-46d9-40a6-8756-38c494041c25/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `shih2026`

- **Question:** When an edit changes the answer, did it change the state that the model computes from, or only push the answer?
- **What they did:** In a state-tracking task they replaced the inner state and checked if the next step followed the rule from the new state. They also compared one-layer replacement with replacement in all later layers, in two chosen model and task settings.
- **What they found:** In the model trained to write running states, the edited state led to the rule-correct next state on 80% and 91% of held-out examples in two tasks. In the two steering settings, one-layer replacement gave under 2% of the gain from patching all remaining layers.
- **For our paper:** Method and danger. A swap that moves our choice might only push a token. Copy their test: check that the new choice is the one legal under the partner's history, and that other logits do not simply follow. It also supports our multi-layer fallback. Support and danger. This is close to our swap in design: a known state, fixed text, a right answer for the edit. It shows that a clean state edit can work. It also shows that a one-layer replacement can look like nothing. We should report how large each edit is compared with natural change.
- **Careful:** The positive result came from a model trained with written traces. The controls that were not trained this way did not show it.

<a id="sobotka2026"></a>

#### Why Do LLMs Struggle in Strategic Play? Broken Links Between Observations, Beliefs, and Actions

Sobotka et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.00226) · [Consensus](https://consensus.app/papers/details/w:ea05838b-d3cd-4795-9623-636c3c5ca041/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `sobotka2026`

- **Question:** When a model plays games with hidden information, where does it go wrong: in its belief, or in turning the belief into a move?
- **What they did:** They read beliefs about hidden game facts from Llama 3.1, Qwen3 and gpt-oss. They followed how belief updates behave as the interaction gets longer, and steered hidden states towards chosen beliefs.
- **What they found:** Inner beliefs were more accurate than what the models said in words. Belief updates drifted away from the correct probability rule as play went on. Beliefs are present when the action is chosen, but their causal effect on the action is weak.
- **For our paper:** Danger. It has a gap between belief and action in repeated play, and it tracks something over time. What it tracks over rounds in the text we saw is the quality of belief updates, not the strength of belief on action. That second curve is our part. Danger. It already shows both of our possible stories in one paper: the state gets worse over time, and the state drives action weakly. We cannot claim the gap itself. Our addition is the matched swap at each choice with equal lag.
- **Careful:** Their results also show belief quality falling with length. A fall in behaviour can come from worse beliefs, so we must show that reading stays level.

<a id="vicentino2026"></a>

#### The Lever Is Late: Causal Control of Long-Horizon Agent Termination Lives in a Task-Matched, Late Action-Commitment Block

Vicentino (2026, Zenodo, preprint, not peer reviewed). [Paper](https://doi.org/10.5281/zenodo.20534218) · [Consensus](https://consensus.app/papers/details/w:57de62c6-5d2e-4b5f-95f8-c24539c97c70/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `vicentino2026`

- **Question:** A coding agent knows that the task is done, so why does it not stop?
- **What they did:** On 99 runs of Qwen3.6-27B on coding tasks, they patched activity from successful runs into runs that never stop, layer by layer.
- **What they found:** The 'task done' signal can be read in the middle layers, but changing it does nothing. The decision to stop appears only in the last 12 or so of 64 layers. Patching late layers made the agent stop in 5 of 12 decision points, and the effect was reliable only when the donor run came from a matching task.
- **For our paper:** Danger to our single-layer choice. A swap in a middle layer can fail only because the choice is made later. It supports our plan to test layers on practice maps and to use a multi-layer band if one layer fails.
- **Careful:** A one-author deposit, not peer reviewed as far as the record shows. The key result rests on 12 decision points.

<a id="zhang2026cma"></a>

#### Memory That Changes Action Is Not Memory That Guides It: Counterfactual Auditing of History-Conditioned Robot Policies

Zhang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.27247) · [Consensus](https://consensus.app/papers/details/w:9350e495-d84a-4451-91a3-1823873636d9/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `zhang2026cma`

- **Question:** If a robot reacts to its memory, does the memory really guide it to the right choice?
- **What they did:** They built pairs of pasts which end in exactly the same present but need different actions. They gave a frozen robot policy one memory or the other and checked which action it chose. They also replaced memory during normal runs, at an early and at a late event.
- **What they found:** At one decision all 24 pairs changed the action, but none changed to the right branch. In normal runs, putting in the opposite history made all 48 runs of each policy follow the donor's target. For one policy, opposite memory moved the first direction towards the donor more than an emptied memory did: by +0.583 at the early event and +0.667 at the late event.
- **For our paper:** The most dangerous design match. Matched pasts, same present, swapped memory, early and late: all of this exists for robots, and their late effect is not smaller. We must cite it and say what is ours: language models, a named legality state which is also read, and equal visit lag.
- **Careful:** They swap the policy's whole history store, not a small part of the inner activity, and do not report a readable-state curve in the passages we saw. The early and late events were not described as matched for lag.

<a id="liu2023dissonance"></a>

#### Cognitive Dissonance: Why Do Language Model Outputs Disagree with Internal Representations of Truthfulness?

Liu et al. (2023, EMNLP, published). [Paper](https://doi.org/10.18653/v1/2023.emnlp-main.291) · [Consensus](https://consensus.app/papers/details/w:0da633d0-bbc0-4e0f-a811-d12ee5b5df90/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `liu2023dissonance`

- **Question:** When a probe and the model's own answer disagree, is the model hiding something?
- **What they did:** They compared probe answers with the model's own answers on factual statements and sorted the disagreements into three classes.
- **What they found:** In many cases the probe looks better only because it is better calibrated on uncertain items, meaning its confidence matches reality better. In some cases each method was better on different inputs.
- **For our paper:** A sober rival explanation. Held but not used can partly be a scoring effect: a trained probe is tuned to the task and the model's output is not. Compare both at the same confidence, and avoid words like 'the model knows but refuses'.
- **Careful:** It studies truth of statements. The point about calibration must be tested in our own data before we use it.

### Go deeper

<a id="balogh"></a>

#### Verification of the Implicit World Model in a Generative Model via Adversarial Sequences

Balogh and Jelasity (2026, ICLR, published). [Paper](https://arxiv.org/abs/2602.05903) · [Consensus](https://consensus.app/papers/details/w:938e5341-83da-4116-aa38-41c23e613da7/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `balogh`

- **Question:** Can we prove that a model trained on chess games really follows the rules of chess?
- **What they did:** They built attackers that play only valid moves but push the model towards an invalid next move. They tested many chess models, and also used board probes in training and in attack.
- **What they found:** None of the models was fully sound (sound means it never gives an illegal move). Under one attack, only 2% to 58% of the illegal moves were legal on the board read by the probe, depending on the model. The authors see a limited causal link between that board and the next move.
- **For our paper:** Support for the held-against-used split in a rule-following game. It also gives a warning for our free walks: ordinary walks may show fewer errors than walks chosen to be hard. Useful against the wrong-map account: in most of these chess models, most illegal moves do not fit the probed board. It is also a danger, because a readable board had little causal role in most models. That is why we need swaps and not only probes.
- **Careful:** These are chess models trained from move sequences, not general language models. The abstract says most models, not all.

<a id="laban2026"></a>

#### LLMs Get Lost In Multi-Turn Conversation

Laban et al. (2026, ICLR, published). [Paper](https://arxiv.org/abs/2505.06120) · [Consensus](https://consensus.app/papers/details/w:1e56e622-c503-4e89-9426-22e627a9918f/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `laban2026`

- **Question:** Do chat models do worse when the task is given piece by piece over many turns?
- **What they did:** They ran large simulations and compared the same tasks in one turn and in many turns, with top open and closed models.
- **What they found:** Performance was lower in many turns, with an average drop of 39% over six generation tasks. Most of the drop was unreliability, not lost ability. After a wrong turn the models did not recover.
- **For our paper:** Shows why the question matters outside graphs. Not recovering after a mistake is also why Test 2 looks at the first illegal move only.
- **Careful:** It measures behaviour only. It does not show if the information was still held inside.

<a id="li2026quotient"></a>

#### Erased, Rerouted, or Rescaled? Post-Training and the Causal Quotient of a Language Model's Belief State

Li et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.05292) · [Consensus](https://consensus.app/papers/details/w:2c1129b1-2ac2-4f1c-9f06-635ed51263b3/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `li2026quotient`

- **Question:** When later training stops rewarding some information, does the model delete it or only stop using it?
- **What they did:** They used models whose inner belief is known exactly, and measured three things separately: can it be read, does the decision depend on it, and how much of the activity it fills.
- **What they found:** Later training mostly moved or shrank the unrewarded information and left it readable. Without a term that ties the model to its older self, decisions could stop using it. Real deletion needed a long period of weight decay.
- **For our paper:** Gives us clean words: erased, rerouted, rescaled. If our late swap weakens while reading stays, 'rerouted' is the nearest word. If the signal only becomes smaller but still works, that is 'rescaled'. Our swap-distance and probe-margin reports help to separate them.
- **Careful:** This is change across training, not across steps. Rescaled information is still used, so a small signal is not the same as an unused one.

<a id="liao2026"></a>

#### Present but Not Remembered: Auditing How Frozen VLAs Encode, Deploy, and Steer Visual History

Liao and Cao (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2607.03372) · [Consensus](https://consensus.app/papers/details/w:8599a57e-8727-4935-95df-f6567e4c7ca4/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `liao2026`

- **Question:** Robot models receive past camera frames. Do they use them?
- **What they did:** They studied three vision-language-action models, which turn pictures and an instruction into robot actions. They read past frames from each layer and put history activity from a donor run into another run, using 250 matched pairs.
- **What they found:** Past frames can be read throughout the network, but almost nothing in them is new compared with the present frame. History affects the action mainly when the present view is badly damaged. Two model families then behave in opposite ways.
- **For our paper:** Method lesson. Readable history may just repeat what is visible now. In our task the present node is the same in both walks, so the legal move cannot be read from the present alone. We should say this clearly.
- **Careful:** It moves through layers, not through steps of an episode, and the runs are open loop, so the model never lives with its own actions.

<a id="majumdar2026"></a>

#### CARD: Diagnosing Belief to Action Routing Failures in Vision Language Models

Majumdar et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.20763) · [Consensus](https://consensus.app/papers/details/w:41146c42-9b23-4391-8024-b8fa63af39dc/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `majumdar2026`

- **Question:** Vision-language models hold beliefs about their partners. Do these beliefs reach the next action?
- **What they did:** They pushed the model along one kind of mental state and watched the prediction of another kind, in a new cooperative grid world.
- **What they found:** The models failed to bring belief information into the prediction of the next action.
- **For our paper:** Another grid-world case of held but not used. It shows that we need more than the bare split to be new.
- **Careful:** The abstract gives no numbers. Read the paper before using it for any strong sentence.

<a id="sharma2026"></a>

#### Dissociating Decodability and Causal Use in Bracket-Sequence Transformers

Sharma et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.22128) · [Consensus](https://consensus.app/papers/details/w:fb5b1f41-f6f8-4fc2-a7ac-a967dc565109/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `sharma2026`

- **Question:** In a model that matches brackets, are the readable facts about nesting really used?
- **What they did:** They trained small transformers on balanced brackets, where the right answer is always known. They read depth and top-of-stack facts, then blocked attention or removed small parts of the hidden activity.
- **What they found:** All the facts were readable. Blocking attention to the true top of the stack hurt long-distance accuracy sharply. Removing the small readable parts of the hidden activity had little effect.
- **For our paper:** Danger for a hidden-activity-only swap. The model may fetch history by attention at the moment of choice, and the readable copy may be a side product. For Gemma our secondary edits on keys and values test this. Danger and support. The held-versus-used gap already exists in a clean state task, so we cannot claim it as new. The appendix is a warning: a direction can look unused at one place and matter at another. Our history-access edits can speak to this. Also, removing random directions of the same low rank hurt more than removing the distance directions, so the random control must be shown.
- **Careful:** Small models trained on one artificial language, with a templated natural-language check.

<a id="sudheendra2026"></a>

#### When Decodability Is Not Enough: Logical Validity Representations, Behavioral Dissociation, and Causal Tests in Language Models

Sudheendra and Srivastava (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.02438) · [Consensus](https://consensus.app/papers/details/w:2c7795fb-9377-4126-8972-647a2625ae68/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `sudheendra2026`

- **Question:** If a model cannot say whether an argument is valid, does it still know inside?
- **What they did:** They tested five open models on matched valid and invalid arguments, read validity from hidden states and edited along the probe direction.
- **What they found:** Answers were near chance, but validity was often almost perfectly readable. Edits along the probe direction had only weak effects which were not specific compared with random edits. Strict leave-one-out tests showed clear limits to how far the reading carries over.
- **For our paper:** Copy the discipline: matched pairs, held-out families and random-direction controls. It also warns that good reading on held-out graphs can still break on a new graph type.
- **Careful:** Near-chance behaviour can mean that the task was never learned. In our case the model must first act legally early in the walk.

<a id="tiwari2026"></a>

#### Decodability is Not Causality: Dissociating Probe Readouts from Behavioral Drivers via SAE Decomposition

Tiwari et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.18080) · [Consensus](https://consensus.app/papers/details/w:cf8d9c27-b5c9-4195-83c0-d69d5549d9cc/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `tiwari2026`

- **Question:** Are the features that a truth probe looks at the same ones that the model uses?
- **What they did:** They broke a true-or-false probe for Gemma2-9B-Instruct into small features with a sparse autoencoder, a tool that splits activity into many simple parts. Then they removed groups of features.
- **What they found:** The features important for the probe and those important for behaviour overlapped only about 12%. Removing the shared ones flipped the output up to 27% of the time, against 6% for probe-only and 1% for random features.
- **For our paper:** Method danger. Our swap directions come from a probe, so part of them may be probe-only. A weak swap can mean the wrong directions. The whole-site swap shows how much effect is possible.
- **Careful:** One model and one truth setting. The result also says some probe features are used, so probes are not useless.

<a id="walsh2026"></a>

#### Representation Without Control: Testing the Realization Effect in Language Models

Walsh and Barkett (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.25151) · [Consensus](https://consensus.app/papers/details/w:7baac8ad-6705-4932-a355-68e8d2ece47e/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `walsh2026`

- **Question:** Do models take risks differently after a paper loss and a real loss, as people do?
- **What they did:** They tested prompts, then read the paper-or-real signal from Gemma, then steered along it.
- **What they found:** The signal was readable at layer 18 and worked on new prompts. Steering along it did not reliably change the risk choice. The pattern in behaviour also did not match the human one.
- **For our paper:** One more clean example of read but not controlling. It is in our plan's comparison table, so cite it there.
- **Careful:** Each case is one decision, so it says nothing about change along a trajectory.

<a id="xun2026"></a>

#### Lagged Coupling: Internal Representations Become Readable Before They Become Causal

Xun (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.01048) · [Consensus](https://consensus.app/papers/details/w:ee1438f4-580d-47fd-ad47-069e56e3f380/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `xun2026`

- **Question:** During training, does information become readable and usable at the same time?
- **What they did:** They followed Pythia models from 160M to 12B parameters over eight saved training points and four task families. At each point they read a target and steered along the same direction.
- **What they found:** The target was readable from step 1,000 at every size. Steering along that direction stayed close to zero effect in 43 of 48 model and checkpoint cells. A repeat on OLMo-2 kept the direction of the result, but weaker.
- **For our paper:** Support for the split and a warning for our Olmo timeline. Reading can be perfect while the probe direction does nothing, for the whole of training. So a flat late swap could be flat everywhere, which is why the early window must show an effect first.
- **Careful:** Time here is training time. 'Lagged' has nothing to do with our visit lag. Their own registered questions about when effects start ended as indeterminate.

<a id="zavattari2026"></a>

#### Human Interventions as Labels: Localizing, Steering, and (Sometimes) Editing the Computations Behind LLM Agent Failures

Zavattari et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.21708) · [Consensus](https://consensus.app/papers/details/w:75d40cba-9c87-4af0-aefc-4a7e8aa210b3/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `zavattari2026`

- **Question:** An agent asks a question although the request is clear. Where inside does this mistake happen?
- **What they did:** They used the moments where an overseer steps in as labels. They learned a direction from these labels and steered with it. Five of thirteen models qualified, including OLMo-3-7B.
- **What they found:** The learned direction flipped 72 to 100% of held-out needless questions. In four of the five model families the belief 'this request is clear' was readable but had no causal effect on the decision.
- **For our paper:** Danger for the Olmo part. A readable but inactive belief is already reported in an Olmo 3 7B model. Our Olmo claim must stay on the swap curve and on the comparison with Olmo Hybrid.
- **Careful:** The abstract does not say which families are the four. Do not write that OLMo is one of them until we read the paper.
