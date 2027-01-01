# 2. Maps and planning inside language models

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

## What this area is about

Think of a friend who can draw the map of your college from memory. Then he walks to the canteen and passes the same gate twice. Was his map wrong? Did he forget it on the way? Or did he have the map and not look at it?

This area asks the same thing about language models. A **world model** is an inner picture of the situation which the text describes, such as a board, a maze or a graph. A **probe** is a small detector which reads that picture from the model's hidden activity. Reading the picture is one question. Whether the model uses it is a second question. A test of use changes the picture and watches the next move.

## The story so far

**2023: the picture exists.** A small model trained only on Othello moves was found to hold the board, and editing that board could change its moves [Li et al. (2023)](#li_othello). The board could then be read in a simpler, linear way [Nanda et al. (2023)](#nanda), and chess gave a similar result [Karvonen (2024)](#karvonen). Ordinary language models hold places and dates too [Gurnee and Tegmark (2024)](#gurnee2024space).

**In the same years: behaviour looks bad.** Models invented roads and got stuck in loops on graph tasks [Momennejad et al. (2023)](#momennejad2023cogeval). GPT-4 alone made working plans in about 12% of cases on average [Valmeekam et al. (2023)](#valmeekam2023). Success can fall fast when a task has more steps [Dziri et al. (2023)](#dziri2023).

**2024: a legal next move is weak proof.** A model of Manhattan taxi routes gave legal turns almost always. But two routes to the same place often did not lead it to accept the same next steps [Vafa et al. (2024)](#vafa). So its map looked broken.

**2025 and 2026: people open the model.** A new study of the taxi model found a very good map inside. The signal for the current place was too weak at hard moments, and nearby places interfered [Beckmann et al. (2026)](#beckmann). In Othello, 90% of 327 illegal moves were legal on the board read from layer 5 of the model, against 11% for other illegal squares [Dubray (2026)](#dubray). In Tower of Hanoi, the inner map was clear at the end of the prompt, became hard to read, and partly came back in another form during the answer [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026).

So we now know that a bad walk does not prove a missing map. We do not have one agreed reason for the bad walk.

## The road to the professor's paper

"Lost in the Movement" by Dalal Alharthi is unpublished. Its main report: graph structure stays readable inside two small models while they make navigation errors. The full notes are in [the professor's paper](../learn/2_professors_paper.md). She separates the **map** (what is known) from **control** (what guides the move). These roads lead there:

1. **Maps in the mind.** The idea of a cognitive map comes from Tolman's experiments with rats in mazes [Tolman (1948)](#tolman1948). His famous shortcut experiment has repeated poorly since then [Duvelle and Grieves (2026)](#duvelle2026), so use the idea, not that experiment, as support. A later review argues that such maps may organise all kinds of knowledge, not only places [Behrens et al. (2018)](#behrens2018map).
2. **Predictive maps.** The successor representation is a table which says, from here, which places you will probably visit soon. Dayan introduced it, as Park and Alharthi note [Park and Alharthi (2026)](#park2026predictive). It was used to explain the hippocampus, a memory area of the brain [Stachenfeld et al. (2017)](#stachenfeld2017), and human choices [Momennejad et al. (2017)](#momennejad2017sr).
3. **Limits of models.** CogEval, the planning studies and the many-step studies above show the failures. Models can also miss information in the middle of a long prompt [Liu et al. (2024)](#liu2024middle).
4. **Comparing two insides.** Her map similarity score uses representational similarity analysis: two systems are compared by which items each one treats as similar [Kriegeskorte et al. (2008)](#kriegeskorte2008).
5. **Looking inside.** The Othello work gave the method. Function vectors showed that the task itself can be carried by a compact inner signal [Todd et al. (2024)](#todd2024function). This supports the thought that "what is the map" and "what should I do" may be separate.

She also wrote, with Ethan Park, a 2026 preprint which uses the successor representation on teams of agents [Park and Alharthi (2026)](#park2026predictive). It studies message links between agents, not activity inside one model. Do not mix the two papers.

One older source is not in our list: Dayan 1993, the first paper on the successor representation. Open the original before you cite it.

## Where people disagree

- **Wrong map or weak use?** Dubray says the rule is applied correctly to a wrong board. Correcting that board made 55% of the illegal moves legal, and a random edit removed 19% [Dubray (2026)](#dubray). In chess, the probed board had little causal role in most models [Balogh and Jelasity (2026)](1_held_or_used.md#balogh). The chess paper also counts how illegal moves fit the probed board, but its table and its text give opposite directions, so we do not use that number.
- **Lost or not used?** Pereira and Zuidema say the map becomes hard to read [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026). Matsutani and colleagues find that the graph is equally readable with few or many solved examples, but is used more when there are more examples [Matsutani et al. (2026)](#matsutani2026fewshot). In games, both problems appear together [Sobotka et al. (2026)](1_held_or_used.md#sobotka2026).
- **Real graph or copying?** One study of walks in the prompt says both happen side by side [Kowalyshyn et al. (2026)](#kowalyshyn).

## What is still open, and our part

In the papers we read here, we did not find one that follows a matched legality swap move by move along a walk, at equal lag, and tests the wrong-map account on the same graphs. That combination is our part. We searched only a part of the literature, so we should say "we did not find", never "nobody did".

These pieces are **not** ours: readable but weakly used knowledge, legality read from activity [Cao et al. (2026)](#cao) [Emami et al. (2026)](#emami2026planners), and patching between prompts which end at the same node [Kowalyshyn et al. (2026)](#kowalyshyn).

## The hardest questions a reviewer can ask

**1. "Maybe legality just fades. Then it is not held."** This is the best attack. Our answer is to measure readability in both windows. If the late reading fails, we must say "not held" and cite [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026). In their paper the loss also depended on the probe: in Qwen the overall shape stayed mostly readable, while reading each disc fell to near chance. So one failed probe is weak proof of "not held". We have no result yet.

**2. "A probe says yes, but the signal may be tiny."** Correct. In the taxi model the place was usually readable, and errors still came from a weak signal [Beckmann et al. (2026)](#beckmann). We should report signal strength at each choice beside accuracy.

**3. "Your late swap is weak because the information moved."** Possible. The number of solved examples moved the graph to other directions, and old probes then failed [Matsutani et al. (2026)](#matsutani2026fewshot). The planned late-fit comparison would answer this, but the plan runs it only if the budget allows. Without it, we have no good answer.

**4. "Late choices are simply longer."** Models that moved well to new maps still failed on longer paths [Tong et al. (2026)](#tong2026shortest). We match lag and report by length. This narrows the problem but does not remove it, because choice number and length grow together.

**5. "Your second wrong-map test may measure difficulty."** Beckmann and colleagues raise this against the compression test [Beckmann et al. (2026)](#beckmann). Ours is closer to the distinction test, but the worry stays. Short continuations of equal length would help.

## Read in this order

1. [Momennejad et al. (2023)](#momennejad2023cogeval): see the failure in plain behaviour.
2. [Li et al. (2023)](#li_othello): learn the read, edit and check method.
3. [Vafa et al. (2024)](#vafa): learn why a legal next move is weak proof.
4. [Beckmann et al. (2026)](#beckmann): see a good map and bad walking in one model.
5. [Dubray (2026)](#dubray): understand the wrong-map account.
6. [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026): meet the strongest rival to our story.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="dubray"></a>

#### Right Rules on a Wrong Board: A STAR Reading of Othello-GPT and of General Language Models

Dubray (2026, Preprints.org, preprint, not peer reviewed). [Paper](https://doi.org/10.20944/preprints202612.0305.v1) · [Consensus](https://consensus.app/papers/details/w:04608d7c-45d0-495e-852d-a25c11777c1b/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `dubray`

- **Question:** When Othello-GPT plays an illegal move, did it forget the rule or does it hold a wrong board?
- **What they did:** The author read the board which the model holds, layer by layer, and compared it with the real board. He then corrected the wrong squares inside the model. He also gave the same positions to general language models and judged only their answers and written reasoning.
- **What they found:** At layer 5, 90% of 327 illegal moves were legal on the board read from the model. For the other illegal squares at the same positions, it was only 11%. Correcting the wrong squares at this layer made 55% of the illegal moves legal. A random edit of the same size removed 19%. A stronger correction reached 67%. So at least a third of the mistakes survive a repair at this layer. In general language models too, the author reads the errors as errors of the board, not of the rule.
- **For our paper:** Danger. If this is true for our graphs, late mistakes mean 'wrong map, used correctly' and not 'right map, not used'. Our wrong-map tests exist because of this paper.
- **Careful:** It is a preprint with one author. The 90% is for layer 5. It was 77% at layer 3, 82% at layer 4 and 88% at layer 6, and we did not see why layer 5 was chosen. A probe shows that a board can be read, not that it is used. The general language models were not opened. We read most of the page, but not its last part.

<a id="li_othello"></a>

#### Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task

Li et al. (2023, ICLR, published). [Paper](https://arxiv.org/abs/2210.13382) · [Consensus](https://consensus.app/papers/details/w:c8ad00c6-52a8-438a-90ce-f5e3d96680a0/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `li_othello`

- **Question:** Does a model trained only on lists of game moves build a picture of the board?
- **What they did:** They trained a GPT variant to predict legal Othello moves, read the board from its activity with probes, and then edited that inner board.
- **What they found:** The board could be read with non-linear probes, and editing the inner board could be used to control the output of the network.
- **For our paper:** Method. This is the basic recipe which we follow: read a state with a probe, change it, and see if the next move changes. Our swap is a stricter version, because the new state comes from a real matched walk.
- **Careful:** The model saw only Othello. The authors say the control works in certain situations, not always.

<a id="momennejad2023cogeval"></a>

#### Evaluating Cognitive Maps and Planning in Large Language Models with CogEval

Momennejad et al. (2023, NeurIPS, published). [Paper](https://arxiv.org/abs/2309.15129) · [Consensus](https://consensus.app/papers/details/w:24cf9a13-6a52-4db6-a949-fd9dc8276ff1/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `momennejad2023cogeval`

- **Question:** Do large language models understand the map behind a planning problem?
- **What they did:** They built CogEval, a careful test method from cognitive science, and gave eight models planning tasks on six graphs, with repeated runs and several kinds of settings and topics.
- **What they found:** Models did well on some simple graphs but failed badly on others. They invented edges, took longer paths and got stuck in loops. The models could list the connected rooms correctly and still fail to use that list in tasks.
- **For our paper:** Support. This is the behaviour behind our question: a model can state the map and still walk in a loop. It also shows why graph type must be recorded.
- **Careful:** It tests answers only and does not look inside the model. The models are from 2023, so do not quote its scores as today's level.

### Core papers

<a id="an2026primitives"></a>

#### From Human Cognition to Neural Activations: Probing the Computational Primitives of Spatial Reasoning in LLMs

An et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2603.26323) · [Consensus](https://consensus.app/papers/details/w:0dd7a01c-704f-484a-ac12-0096a9b79f0f/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `an2026primitives`

- **Question:** Do good scores on spatial tasks mean that a model has a real inner space?
- **What they did:** They split spatial reasoning into three basic skills, one of them updating a position step by step, and used probes, feature analysis and causal edits in English, Chinese and Arabic.
- **What they found:** Spatial information was present in the middle layers and could influence behaviour, but it was short-lived, split across task types and only weakly joined to the final answer.
- **For our paper:** Support and danger. 'Present but weakly joined to the answer' is close to our idea. 'Short-lived' is the competing idea that the state fades. We need to separate the two.
- **Careful:** We read only the abstract, so we do not know how strong the effects are. It is a preprint.

<a id="beckmann"></a>

#### World Modeling in Transformers

Beckmann et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.21748) · [Consensus](https://consensus.app/papers/details/w:53e9f29c-e133-4ce6-9c4f-ad181f00a409/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `beckmann`

- **Question:** When a model makes navigation mistakes, is its map wrong, or does it fail to use a good map?
- **What they did:** They opened TaxiGPT, a transformer trained on random walks through Manhattan, and used probes and targeted edits to find its map, its position tracking and its sense of direction to the goal.
- **What they found:** The map inside is faithful: 99.6% of intersections could be decoded with at least 90% accuracy. Illegal moves came mostly from a weak signal for the current place plus interference from other places, and making the correct position signal stronger raised legal rides on the stress test from 91.5% to 97.3%.
- **For our paper:** Danger and method. It gives a third answer between 'not held' and 'held but not used': the state is held, but its signal is too weak to win. We must report how strong the legality signal is at early and late choices, not only whether a probe can read it.
- **Careful:** The model was trained only on taxi routes, so it is not a general language model. This is a preprint, and we read most of the main text but not the appendices.

<a id="cao"></a>

#### From States to Dynamics: Detecting Rule Violations in OthelloGPT

Cao et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.29715) · [Consensus](https://consensus.app/papers/details/w:d5152738-1fcb-411b-b1d3-388d0cf76dd4/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `cao`

- **Question:** Can we see from the inside that a rule was broken in an Othello game?
- **What they did:** They split the rules of Othello into three kinds, trained linear probes for legal and illegal moves, and built a detector from how far the activity jumps between two moves.
- **What they found:** Linear probes separated legal from illegal moves and also told the three kinds of violation apart. The jump-size detector, which needs no labels, found illegal moves above chance.
- **For our paper:** Baseline and danger for Test 2. Jump size is a cheap signal, so our combined baseline must contain an activation-change feature, and our warning must add something on top of it. Reading legality from activity is not new.
- **Careful:** It is a preprint about one small game model. The abstract speaks of identifying illegal moves. It does not claim a warning one move before.

<a id="emami2026planners"></a>

#### A Close Look At World Model Recovery In Supervised Fine-Tuned LLM Planners

Emami et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.03685) · [Consensus](https://consensus.app/papers/details/w:8ea734e3-f84e-4f44-b141-a36dc2d8cfef/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `emami2026planners`

- **Question:** When a model is trained to write plans, does it also learn which actions are valid?
- **What they did:** They fine-tuned models on plans and compared what probes can read with what the models' own output probabilities say.
- **What they found:** Models learned to encode action validity in a linear way. Some models whose output probabilities were poor at judging validity could still separate valid from invalid actions inside.
- **For our paper:** Support and danger. This is 'legality readable, output weak' in planning, so we cannot claim to be first with that finding. Our part is the measured response to a matched swap along a walk.
- **Careful:** The models were fine-tuned for planning. Separation inside does not show that the signal is used. It is a preprint.

<a id="kowalyshyn"></a>

#### Belief or Circuitry? Causal Evidence for In-Context Graph Learning

Kowalyshyn et al. (2026, BlackboxNLP, published). [Paper](https://arxiv.org/abs/2605.08405) · [Consensus](https://consensus.app/papers/details/w:3ce5af3c-44b3-4a2c-8650-18714146b0cd/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `kowalyshyn`

- **Question:** When a model reads walks on an unknown graph, does it learn the graph or only copy recent pairs of words?
- **What they did:** They gave Llama-3.1-8B random walks from a grid and a ring, then patched the activity between prompts which end at the same node, and also added a graph direction.
- **What they found:** Patching the final position moved 0.60 of the preference at layer 16 and 0.99 at layer 30. Adding one general direction recovered only 0.45, while random and shuffled controls stayed near zero. The authors conclude that graph inference and copying work together.
- **For our paper:** Support and danger. Single-layer patching at the last position can move graph choices in an ordinary 8B model, which is good news for our swap site. But pairs with the same current node and different context are already used here, so we cannot claim that idea as new.
- **Careful:** Their pairs differ in the whole graph, not in which nodes were visited. There is no rule about not going back. They tested one model.

<a id="li2026maze"></a>

#### Do LLMs Build Spatial World Models? Evidence from Grid-World Maze Tasks

Li et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.10690) · [Consensus](https://consensus.app/papers/details/w:fac69f04-fa64-41b1-9e05-a68fa206b8ad/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `li2026maze`

- **Question:** Do current chat models build a stable map when they solve mazes?
- **What they did:** They tested four commercial models on small mazes in two formats, a list of connections and a drawn grid, and asked repeated distance questions.
- **What they found:** Gemini reached 80 to 86% on small mazes with connection lists, but 16 to 34% with drawn grids. Models also treated a repeated question as a new one instead of using the earlier work.
- **For our paper:** Support and method. The format of the map changes the result a lot, so our map format must be frozen and tested with three wordings. It also shows this problem in newer models.
- **Careful:** It looks only at answers and written reasoning, not inside the models. The authors conclude there is no robust world model, but that cannot be proved from answers alone. It is a preprint.

<a id="matsutani2026fewshot"></a>

#### Few-Shot Demonstrations Elicit the Use of In-Context World Representations in LLMs

Matsutani et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.24352) · [Consensus](https://consensus.app/papers/details/w:d3f73500-64aa-4abd-8979-c7af53d2ae06/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `matsutani2026fewshot`

- **Question:** Can solved examples from other worlds make a model use a graph which it has already learned from the prompt?
- **What they did:** They gave models walks on hidden graphs and asked for a move two steps to the right, with 0 to 32 solved demonstrations. They probed the graph and removed it from the activity.
- **What they found:** With more demonstrations the task went better, but the graph was equally readable. The graph moved to a different part of the activity space, and removing it hurt the choice more than before, compared with a random control.
- **For our paper:** Danger and method. 'Equally readable, differently used' is already shown here. Also, a probe trained with one number of demonstrations failed to read the graph under another. So we must fix the number of solved examples and test whether our early probe still fits at late choices.
- **Careful:** Use changes here with the number of demonstrations, not along a walk. The authors call the use partial. It is a preprint.

<a id="park2026predictive"></a>

#### Predictive Maps of Multi-Agent Reasoning: A Successor-Representation Spectrum for LLM Communication Topologies

Park and Alharthi (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.11453) · [Consensus](https://consensus.app/papers/details/w:99fb18b3-a3cf-4624-bc9b-86323fa868e2/?utm_source=claude_desktop) · Tests  · We read parts of the text · BibTeX key `park2026predictive`

- **Question:** Can the shape of a team of language model agents tell us in advance how the team will fail?
- **What they did:** They treat the message links between agents as a graph, compute its successor representation (a table of which places you will visit soon), and compare three numbers from it with a 12-step state-tracking task using Qwen2.5-7B-Instruct.
- **What they found:** One number, the condition number, ordered the three team shapes correctly for robustness. The spectral radius gave exactly the reverse order for total error, and the authors explain this by small biases which add up along a chain.
- **For our paper:** Background for the professor's thinking. It shows her use of predictive maps and the idea that errors grow along a sequence. It is a different question from ours: it studies links between agents, not activity inside one model.
- **Careful:** Only three team shapes were compared, so a perfect rank correlation means little. The authors say this themselves. It is a preprint, and Alharthi is the second author.

<a id="tong2026shortest"></a>

#### Generalization in LLM Problem Solving: The Case of the Shortest Path

Tong et al. (2026, ICLR, published). [Paper](https://arxiv.org/abs/2604.15306) · [Consensus](https://consensus.app/papers/details/w:71ae7db0-e991-4de0-9aa4-1d68da5af089/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `tong2026shortest`

- **Question:** When a model learns shortest paths, does it generalise to new maps and to longer paths?
- **What they did:** They built an artificial shortest-path world where training data, training method and answer method can be changed one at a time.
- **What they found:** Models moved well to new maps but kept failing on longer paths, which the authors explain by instability in repeating the same step. More effort at answer time helped but did not fix this.
- **For our paper:** Danger. New maps can be easy while longer walks are hard. So a late failure on a new graph may be a length problem. We must show results by walk length.
- **Careful:** The models were trained for this artificial task, so it is not direct evidence about ready-made models.

<a id="baumgartner"></a>

#### Cognitive Maps in Language Models: A Mechanistic Analysis of Spatial Planning

Baumgartner et al. (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2511.13371) · [Consensus](https://consensus.app/papers/details/w:464ae3a5-e54f-492f-ac2f-776c109ad5e0/?utm_source=claude_desktop) · Tests 1 · We read the full text · BibTeX key `baumgartner`

- **Question:** Do small language models build a real map of a grid, or do they only follow the path?
- **What they did:** They trained GPT-2 small models on 4 by 4 grids, one on random walks and others on shortest paths, then used probes, ablation (switching parts off) and patching.
- **What they found:** The random-walk model built a map: coordinates could be read from the middle layers, and from layer 8 it no longer needed the old direction words. The shortest-path models stayed dependent on the direction words through all 12 layers.
- **For our paper:** Method and warning. Two models can do the same task with different inner methods, so one swap site may work in one model and fail in another. It supports our rule of choosing the layer for each model on practice maps.
- **Careful:** The next step accuracy of the random-walk model was 100% at 2 to 3 steps, fell to 71% near 11 steps and rose again beyond 30 steps. So a drop along a walk is not always a loss of state. The authors list the small grid and small model as limits.

<a id="li2025worldmodel"></a>

#### What Does it Mean for a Neural Network to Learn a "World Model"?

Li et al. (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2507.21513) · [Consensus](https://consensus.app/papers/details/w:846defa8-5a26-4bd0-9f0a-7c5e680ce14d/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `li2025worldmodel`

- **Question:** When are we allowed to say that a network has learned and uses a world model?
- **What they did:** They wrote exact conditions, based on linear probing, for saying that a computation really passes through a representation of the world.
- **What they found:** They add checks that the so-called world model is not a trivial result of the data or the task.
- **For our paper:** Method. It gives us careful words. We should say 'legality is readable and the choice responds to a swap', and not simply 'the model has a map'.
- **Careful:** It covers the state of the world only and leaves the effect of actions to later work. It is a preprint without a new test of large models in the abstract.

<a id="gurnee2024space"></a>

#### Language Models Represent Space and Time

Gurnee and Tegmark (2024, ICLR, published). [Paper](https://arxiv.org/abs/2310.02207) · [Consensus](https://consensus.app/papers/details/w:44d3ae37-5bbc-4b92-b8dd-1a233104f130/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `gurnee2024space`

- **Question:** Do language models hold a picture of real space and time?
- **What they did:** They trained probes on Llama-2 models with places from the world, the US and New York City, and with dates of people, artworks and news. In an appendix they also fixed the value of one 'time neuron' in Llama-2-7b and watched the predicted decade.
- **What they found:** Space and time could be read with linear probes at several scales, and the result was stable across different wordings. For a song, a movie and a book, changing the one time neuron could change the predicted decade of publication.
- **For our paper:** Background. It shows that ordinary language models hold map-like facts from training. Our maps are different: they are new and written in the prompt.
- **Careful:** Reading a map is not the same as using it, and the authors say so too. The neuron test is small: one neuron, one model and three examples. It is about time, not about a map of places.

<a id="liu2024middle"></a>

#### Lost in the Middle: How Language Models Use Long Contexts

Liu et al. (2024, TACL, published). [Paper](https://arxiv.org/abs/2307.03172) · [Consensus](https://consensus.app/papers/details/w:710471c2-98ae-4b94-a257-f0edd90c63e7/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `liu2024middle`

- **Question:** Do language models use all parts of a long prompt equally well?
- **What they did:** They moved the needed information to different positions in the prompt, in question answering and in a key and value lookup task.
- **What they found:** Models were often best when the information was at the start or the end, and clearly worse when it was in the middle.
- **For our paper:** Danger. In our walks, the place of a visited node in the text changes with the choice number. Position alone could cause an early and late difference, so the lag matching and the text-only baseline are necessary. Position is a hidden difference in our pairs. When history changes, the blocked name also moves to another position. This is why we match lag and record positions.
- **Careful:** It is about long prompts. Our prompts are shorter, so the effect may be smaller. We have not measured it.

<a id="spies2024maze"></a>

#### Transformers Use Causal World Models in Maze-Solving Tasks

Spies et al. (2024, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2412.11867) · [Consensus](https://consensus.app/papers/details/w:6acf1b29-4801-453f-851d-c69441f00435/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `spies2024maze`

- **Question:** Do transformers that solve mazes use an inner map of the maze?
- **What they did:** They found maze features with sparse autoencoders (a tool that splits activity into simple parts) and with attention patterns, then switched single features on or off.
- **What they found:** The features had a causal role. It was easier to switch a feature on than to switch it off.
- **For our paper:** Method. Our swap does both at once: it adds one legal move and removes another. If adding is easier than removing, the average can hide it, so we should report the two sides separately.
- **Careful:** The models were trained on mazes only. It is a preprint.

<a id="vafa"></a>

#### Evaluating the World Model Implicit in a Generative Model

Vafa et al. (2024, NeurIPS, published). [Paper](https://arxiv.org/abs/2406.03689) · [Consensus](https://consensus.app/papers/details/w:80600bd4-6dfd-4388-ac9f-226f0b24c506/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `vafa`

- **Question:** How can we check if the world model inside a sequence model is really consistent?
- **What they did:** They made two tests. Compression: two histories that reach the same state must allow the same next steps. Distinction: two histories that reach different states must be told apart by some next steps. They tried them on Manhattan routes, a board game and logic puzzles.
- **What they found:** Models that looked almost perfect on next-step tests did badly here. The random-walk taxi model scored 1.00 on the next-token test, but 0.50 on compression, while its distinction recall was 1.00.
- **For our paper:** Method. Our second wrong-map test comes from here and is closest to the distinction test. It shows why 'the next move is legal' is too weak as proof of a good map.
- **Careful:** The scores depend on a probability cut-off chosen by the authors. Beckmann and colleagues later argue that, for the taxi model, the compression failures come from hard long routes and not from a confused location.

<a id="dziri2023"></a>

#### Faith and Fate: Limits of Transformers on Compositionality

Dziri et al. (2023, NeurIPS, published). [Paper](https://arxiv.org/abs/2305.18654) · [Consensus](https://consensus.app/papers/details/w:72202b30-ac69-4e8a-879c-324e2707c9b4/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `dziri2023`

- **Question:** Why do strong models fail on simple problems with many steps?
- **What they did:** They wrote multiplication, logic puzzles and a dynamic programming problem as graphs of small steps, and measured how models do as the graphs grow.
- **What they found:** The results suggest that models match pieces they have seen instead of learning a general method, and the authors give theory for why success can fall fast as tasks get more complex.
- **For our paper:** Danger. A late error can come simply from more steps. This is why we compare early and late choices at equal lag and report results by walk length and number of legal moves.
- **Careful:** It is about final answers in multi-step tasks. It does not show what is held inside at each step.

<a id="nanda"></a>

#### Emergent Linear Representations in World Models of Self-Supervised Sequence Models

Nanda et al. (2023, BlackboxNLP, published). [Paper](https://arxiv.org/abs/2309.00941) · [Consensus](https://consensus.app/papers/details/w:bd0daca6-1800-4549-885e-0572630c8028/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `nanda`

- **Question:** Is the inner board of Othello-GPT stored in a simple, straight-line form?
- **What they did:** They probed the same Othello model again, but asked for 'my colour' and 'opponent's colour' instead of black and white, and edited the state with simple vector addition.
- **What they found:** The board can be read with linear probes when it is described from the current player's side, and simple vector arithmetic controls the model's behaviour.
- **For our paper:** Method. It supports our use of linear directions for the swap. It also teaches that a probe can fail only because we asked in the wrong words, so 'visited' and 'legal' must be defined from the model's side.
- **Careful:** A failed linear probe does not prove that the information is absent. The earlier paper had failed with linear probes on the same model.

<a id="valmeekam2023"></a>

#### On the Planning Abilities of Large Language Models - A Critical Investigation

Valmeekam et al. (2023, NeurIPS, published). [Paper](https://arxiv.org/abs/2305.15771) · [Consensus](https://consensus.app/papers/details/w:e36ba143-12ab-47d6-9af2-4d046b242278/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `valmeekam2023`

- **Question:** Can language models make plans that really work, without help?
- **What they did:** They made planning problems like those of the International Planning Competition, and tested models alone and as helpers for a classical planner.
- **What they found:** Alone, the best model (GPT-4) made working plans in about 12% of cases on average. As a source of hints for a proper planner the results were better.
- **For our paper:** Background. It separates two questions which we also separate: is the final plan correct, and is there useful information in the model's output.
- **Careful:** This is a 2023 result about older models. It tells us about failure, not about the inner cause.

<a id="einarsson2026mazeeval"></a>

#### MazeEval: A Benchmark for Testing Sequential Decision-Making in Language Models

Einarsson (2026, LREC, published). [Paper](https://doi.org/10.63317/4nm93hckcaf2) · [Consensus](https://consensus.app/papers/details/w:1fcac434-6587-480a-8457-3326f771b45f/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `einarsson2026mazeeval`

- **Question:** How do language models fail when they walk through a maze without seeing it?
- **What they did:** Eight strong models walked through mazes of growing size with only coordinates and distances to walls.
- **What they found:** Except for one model, they failed beyond 9 by 9 mazes, and all failures were loops: the same cell visited at least 10 times.
- **For our paper:** It shows that going back to visited places is a real way to fail, also for large models.
- **Careful:** Grid mazes and function calls, not our kind of map or prompt.

### Go deeper

<a id="chawla2026metaothello"></a>

#### MetaOthello: A Controlled Study of Multiple World Models in Transformers

Chawla et al. (2026, ICML, published). [Paper](https://arxiv.org/abs/2602.23164) · [Consensus](https://consensus.app/papers/details/w:d4dc8278-c123-439c-a1f8-4ee57ef0c9dc/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `chawla2026metaothello`

- **Question:** If one model learns several games with different rules, does it keep one board or many?
- **What they did:** They trained small GPT models on mixed versions of Othello and tested whether a probe from one version can change the model's play in another.
- **What they found:** The models used a mostly shared board. Probes from one version could edit the state in another almost as well as matched probes. Later layers became special to each game when rules partly overlapped.
- **For our paper:** Method. It suggests that state and rule can sit in different layers. That helps us choose a site: too early may carry the map without the rule, too late may carry only the final choice.
- **Careful:** These are small models trained only on the games. The finding may not carry over to general language models.

<a id="duvelle2026"></a>

#### Tolman's Sunburst Maze 80 Years on: A Meta‐Analysis Reveals Poor Replicability and Little Evidence for Shortcutting

Duvelle and Grieves (2026, European Journal of Neuroscience, published). [Paper](https://doi.org/10.1111/ejn.70365) · [Consensus](https://consensus.app/papers/details/w:9012e1fd-4794-4e69-9d76-b31efd2c6d10/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `duvelle2026`

- **Question:** Does Tolman's best known shortcut experiment repeat?
- **What they did:** They reviewed a dozen attempts to repeat it with rats, squirrel monkeys and humans.
- **What they found:** Only 17% of the experiments showed the shortcut. Most animals had other habits or no preference.
- **For our paper:** A warning for our introduction. Do not write that rats proved the cognitive map with this maze. It is also a good lesson: one beautiful experiment is not enough.
- **Careful:** The authors say that this does not challenge the wider idea of cognitive maps, which has other evidence.

<a id="jiang2026aggregation"></a>

#### Lost in Aggregation: A Multi-Scale Diagnostic Benchmark for LLM Spatial Navigation

Jiang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.22219) · [Consensus](https://consensus.app/papers/details/w:0157267e-bf12-41ab-b2a5-d3c9857056a7/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `jiang2026aggregation`

- **Question:** At which level do language models get lost in a maze?
- **What they did:** They made 1,050 mazes of seven sizes and tested three chat models on whole routes and on small questions about walls, junctions and direction to the goal.
- **What they found:** Whole routes failed almost always from 10 by 10, while the small questions were still answered at 30 to 75% far beyond that size. They labelled the first wrong move in 1,484 failed routes which had at least one readable move. About 59% of the error mix was at the middle level (junctions and dead ends), 39% at the level of single steps, and 1% at the level of the general direction. Inside whole routes, junction accuracy fell from 74% in the smallest mazes to 12% at 30 by 30. Asked alone at that size, it was 40%.
- **For our paper:** Support and method. Looking at the first error is what our Test 2 also does. Junctions matter, so the number of legal moves must be in our baseline.
- **Careful:** It is behaviour only, with route answers in one go. One mistake can get more than one label. Failed answers without a readable move are left out of the 1,484. It is a preprint.

<a id="ziomek2026wikirace"></a>

#### LLM-WikiRace Benchmark: How Far Can LLMs Plan over Real-World Knowledge Graphs?

Ziomek et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2602.16902) · [Consensus](https://consensus.app/papers/details/w:ae6fa1ac-e21b-4314-840f-541655f25376/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `ziomek2026wikirace`

- **Question:** How well can the newest models find a path through Wikipedia links?
- **What they did:** They let many open and closed models click from page to page to reach a target page.
- **What they found:** The best models did very well on easy games, but the best one won only 23% of hard games. Even strong models often went into loops after a mistake instead of recovering.
- **For our paper:** Support for the importance of the problem. Walking back into old places is seen in large recent models too, not only in small ones.
- **Careful:** The full map is not given to the model here, so an error can come from missing knowledge. It is a preprint and does not look inside the models.

<a id="martorell2025grid"></a>

#### From Text to Space: Mapping Abstract Spatial Models in LLMs During a Grid-World Navigation Task

Martorell (2025, Communications in Computer and Information Science, published). [Paper](https://arxiv.org/abs/2502.16690) · [Consensus](https://consensus.app/papers/details/w:617da4c5-9c33-4e5d-aef0-992329445c00/?utm_source=claude_desktop) · Tests 1, 2 · We read only the abstract · BibTeX key `martorell2025grid`

- **Question:** How does the text format of a grid change navigation and the inner activity of a model?
- **What they did:** The author tested models of several sizes on a walk to a goal and looked for units in LLaMA-3.1-8B which follow position and correct action.
- **What they found:** Coordinates in the text gave better success than the other formats. Some units in the middle layers were linked to the agent's position and to whether an action is correct, in every format.
- **For our paper:** Support for Tests 1 and 2. It suggests that 'is this action correct' can be read in the middle layers of an ordinary 8B model.
- **Careful:** The link is a correlation. The abstract does not report a causal test.

<a id="karvonen"></a>

#### Emergent World Models and Latent Variable Estimation in Chess-Playing Language Models

Karvonen (2024, COLM, published). [Paper](https://arxiv.org/abs/2403.15498) · [Consensus](https://consensus.app/papers/details/w:0a3cc3a7-9a77-46c0-aa00-cf1635810ee7/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `karvonen`

- **Question:** Does the Othello finding also hold for chess with real games?
- **What they did:** The author trained a model to predict the next character of chess games, read the board with linear probes and edited the inner board.
- **What they found:** The model holds a board state which can be edited. It also estimates the skill of the player, and adding a player skill vector raised its win rate by up to 2.6 times.
- **For our paper:** Support and warning. The model stores hidden facts beyond the board, so a swap may also carry other facts, such as how good the walk so far looks. This is a reason for our null-history controls.
- **Careful:** Balogh and Jelasity later tested many chess models and found that the probed board had no causal role in next-token prediction in most of them.

<a id="todd2024function"></a>

#### Function Vectors in Large Language Models

Todd et al. (2024, ICLR, published). [Paper](https://arxiv.org/abs/2310.15213) · [Consensus](https://consensus.app/papers/details/w:8fe9bd39-a381-48e0-82aa-712792d2696c/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `todd2024function`

- **Question:** Is there a compact inner signal which tells the model which task to do?
- **What they did:** They used causal tests on tasks taught by examples in the prompt, and collected the output of a small number of attention heads into one vector.
- **What they found:** This function vector can start the task in new prompts which look different, with strong causal effects in the middle layers.
- **For our paper:** Support and warning. The rule of the task may be carried separately from the state of the map. So a late error could come from losing the rule 'do not go back' and not from losing the visited nodes. Our swap touches only the legality part.
- **Careful:** The tasks are taught by examples in the prompt. The parts we read do not study walks on graphs.

<a id="wang2024alpine"></a>

#### ALPINE: Unveiling The Planning Capability of Autoregressive Learning in Language Models

Wang et al. (2024, NeurIPS, published). [Paper](https://arxiv.org/abs/2405.09220) · [Consensus](https://consensus.app/papers/details/w:c772234c-1426-4e16-9e22-fc2247171840/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `wang2024alpine`

- **Question:** What can a transformer learn about a network just from next-word prediction?
- **What they did:** They gave a mathematical analysis of path finding in a network and checked it with experiments.
- **What they found:** Transformers can store which nodes are neighbours and part of which nodes can be reached. They could not join known pieces into new paths by transitivity (if A leads to B and B to C, then A leads to C).
- **For our paper:** Background. Neighbour knowledge and longer path knowledge are different things. Our Legal label needs only neighbours and visited nodes, which keeps our test simple.
- **Careful:** The network is learned in training here. In our task it is written in the prompt.

<a id="behrens2018map"></a>

#### What Is a Cognitive Map? Organizing Knowledge for Flexible Behavior

Behrens et al. (2018, Neuron, published). [Paper](https://doi.org/10.1016/j.neuron.2018.10.002) · [Consensus](https://consensus.app/papers/details/w:28b1a80d-3718-4722-8ce7-86f6f46b2965/?utm_source=claude_desktop) · Tests  · We read only the abstract · BibTeX key `behrens2018map`

- **Question:** Is a cognitive map only for places, or for all kinds of knowledge?
- **What they did:** This is a review of brain studies and theories about how knowledge is organised.
- **What they found:** The authors argue that map-like codes seen in navigation may be one case of a general way to organise knowledge, which supports flexible behaviour.
- **For our paper:** Background. It explains why people use the word 'map' for things which are not streets, such as a graph written in a prompt.
- **Careful:** It is a review about brains and artificial agents. It is not evidence about language models.

<a id="momennejad2017sr"></a>

#### The successor representation in human reinforcement learning

Momennejad et al. (2017, Nature Human Behaviour, published). [Paper](https://doi.org/10.1038/s41562-017-0180-8) · [Consensus](https://consensus.app/papers/details/w:ae397b47-03f6-4171-a0e8-840ca0b80925/?utm_source=claude_desktop) · Tests  · We read only the abstract · BibTeX key `momennejad2017sr`

- **Question:** Do people plan by storing predictions about future places?
- **What they did:** They ran two behaviour studies with humans, where either the rewards or the order of events was changed after learning.
- **What they found:** People showed different sensitivity to the two kinds of change, as the successor representation predicts: easy adjustment when rewards change, and less when the sequence of events changes.
- **For our paper:** Background. It gives a clear example of knowledge which is present but not flexible, which is close in spirit to our question.
- **Careful:** These are human studies about reward learning. Do not use them to explain a model's activity.

<a id="stachenfeld2017"></a>

#### The hippocampus as a predictive map

Stachenfeld et al. (2017, Nature Neuroscience, published). [Paper](https://doi.org/10.1038/nn.4650) · [Consensus](https://consensus.app/papers/details/w:a26fc3d5-b900-4758-b2ac-b2eea19497b8/?utm_source=claude_desktop) · Tests  · We read parts of the text · BibTeX key `stachenfeld2017`

- **Question:** What kind of map would help an animal the most in getting future reward?
- **What they did:** They built a theory where the hippocampus (a memory area of the brain) stores predictions of which places come next, and compared it with known brain recordings.
- **What they found:** Such a predictive map explains several findings which a plain geometric map does not explain, for example that place cells depend on reward and on the animal's habits.
- **For our paper:** Background for the professor's paper. It gives the meaning of 'predictive map' and 'successor representation'.
- **Careful:** It is a model of the brain. A similar pattern in a language model would not prove the same mechanism.

<a id="kriegeskorte2008"></a>

#### Representational similarity analysis – connecting the branches of systems neuroscience

Kriegeskorte et al. (2008, Frontiers in Systems Neuroscience, published). [Paper](https://doi.org/10.3389/neuro.06.004.2008) · [Consensus](https://consensus.app/papers/details/w:721724ec-2471-4459-92a0-22b5754d7eb6/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `kriegeskorte2008`

- **Question:** How can we compare the inside of a brain with the inside of a model, when their parts do not match one to one?
- **What they did:** They compare, for each system, which pairs of items it treats as similar. Then they compare these similarity tables with each other.
- **What they found:** They call the method representational similarity analysis (RSA) and show it on brain images and computer models of vision.
- **For our paper:** This is the method behind the 'map similarity' score in the professor's paper. We use probes and swaps instead.
- **Careful:** A high similarity says that two tables look alike. It does not say that the system uses this information.

<a id="tolman1948"></a>

#### Cognitive maps in rats and men.

Tolman (1948, Psychological Review, published). [Paper](https://doi.org/10.1037/h0061626) · [Consensus](https://consensus.app/papers/details/w:57c2473b-15cb-4404-b60d-35f85b62565e/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `tolman1948`

- **Question:** Does a rat in a maze learn only a chain of responses, or something like a map?
- **What they did:** The paper describes many maze experiments with rats, most of them from the Berkeley laboratory, and compares two schools of explanation.
- **What they found:** It is the usual source for the idea of a cognitive map, an inner picture of a place which guides movement.
- **For our paper:** The root of the word 'map' in the professor's paper and in ours. Cite it for the idea only.
- **Careful:** Later work questions both the famous shortcut experiment and the usual reading of this paper. See Duvelle and Grieves (2026) in this list.

<a id="bhimavarapu2026"></a>

#### Prediction, Symmetry, and Causal Interventions in a Tic-Tac-Toe Transformer

Bhimavarapu (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.20090) · [Consensus](https://consensus.app/papers/details/w:258c68bf-c3a9-4e52-a2de-58fa61dfb6a7/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `bhimavarapu2026`

- **Question:** If a small model predicts games well, does it also play well, and can an edit inside change that?
- **What they did:** The author trained a one-layer model with 204,301 parameters on random complete games of tic-tac-toe, three times with different seeds. Then activity in its feed-forward layer was exchanged between matched legal positions, in both directions. The partner position has the same move number and the same player, but no immediate win.
- **What they found:** The exchanges moved the choice in the predicted direction in all three models. Reversing eight chosen output vectors raised the choice of an immediate win by 74.98 points. But the edited models predicted the training games less well, and a perfect opponent could still beat every one of them.
- **For our paper:** Method. It already uses exchange between matched legal positions, in both directions, with random controls of the same size. We should do the same. It does not do Test 1: the partner is another board, not the same place with another history, and the target is winning and not legality. Early against late, a probe curve and large language models are left for us.
- **Careful:** A toy model with one layer, by one author. The edit was chosen to help winning, so it does not show what the model does naturally. We read the abstract and the author's public code notes, not the paper itself. Preprint.

### Also important here, with the card on another page

- [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026): Transformers Struggle to Use Their Emergent World Models: Revisiting the Tower of Hanoi, and the Illusion of Thinking
- [Sobotka et al. (2026)](1_held_or_used.md#sobotka2026): Why Do LLMs Struggle in Strategic Play? Broken Links Between Observations, Beliefs, and Actions
- [Balogh and Jelasity (2026)](1_held_or_used.md#balogh): Verification of the Implicit World Model in a Generative Model via Adversarial Sequences
