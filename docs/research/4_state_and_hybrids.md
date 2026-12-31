# 4. State tracking and hybrid models

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

## What this area is about

Think of a shopkeeper with a notebook. One helper answers every question by turning back the pages and reading. Another helper keeps only a small slate, and rubs out and rewrites it after each sale.

In a text too, the world changes, and the model must know the present state. This is called **state tracking**. When the state is about things and people, it is called **entity tracking**.

**Attention** is the first helper. It looks back at earlier words. What it stores for this is the **key-value cache**: one key (a label) and one value (the content) for each earlier token, in each attention layer. A **recurrent layer** is the second helper. It keeps a **recurrent state** of fixed size and updates it at each token. A **hybrid model** has both. Qwen3.5 and Olmo Hybrid are hybrids. Olmo 3 and Gemma 4 use attention only.

In our task the state is the list of visited places. The question of this area is where such a list lives, and what makes the model use it.

## The story so far

**First, only answers were checked.** A box test asked models for the final contents after several moves. Without extra training, only the models which had seen much code could do it [Kim and Schuster (2023)](#kim_entity).

**Then theory gave a hope and a warning.** Recurrent models looked natural for tracking. But an analysis showed that common state-space models, one kind of recurrent model, have limits very similar to transformers [Merrill et al. (2024)](#merrill_illusion). A small change in the update rule removes part of this limit [Grazzi et al. (2025)](#grazzi). Gated DeltaNet, the recurrent layer in our hybrids, can erase fast and also correct one item [Yang et al. (2025)](#yang_gdn).

**Next came large hybrids.** Olmo Hybrid replaced the sliding-window attention of Olmo 3 with Gated DeltaNet layers and reached the same MMLU score with 49% fewer training tokens [Merrill et al. (2026)](#merrill_olmo). A token-by-token comparison found the hybrid better on entity tracking and the attention-only model better on closing brackets [Li and Merrill (2026)](#li_merrill).

**Then people looked inside.** In attention-only models, one study found no running update of the world. The model gathers what it needs at the last token, when the question is clear [Tang et al. (2026)](#tang_et). In hybrids, exact facts come from the attention cache, while the recurrent state carries language and style [Afendulev et al. (2026)](#afendulev).

**In late 2026 the picture became finer.** Recurrent layers help to build the query, which is the search question that attention uses [Zeng et al. (2026)](#zeng_query). They also write into the attention cache while the model reads. In one study of exact lookup, swapping the final recurrent state changed no answers in the four main models, but replacing the earlier recurrent work changed all of them [Liang and Jha (2026)](#liang_commit).

## Where people disagree

- **Do hybrids track better?** The token-level study favours the hybrid on entity tracking [Li and Merrill (2026)](#li_merrill). Another study of the same two families finds no general advantage once the model writes its reasoning [Rawat et al. (2026)](#rawat).
- **Is the recurrent state weak?** Several papers find a small effect on exact facts [Afendulev et al. (2026)](#afendulev), [Dubovikov et al. (2026)](#dubovikov). One reports that recurrent swaps changed every answer in Qwen3.5, in a paper which also trains that path to matter [Mao and Feng (2026)](#mao_spoils). Another finds that later recurrent layers can be read as a memory in some hybrids [Kale et al. (2026)](#kale).
- **Does length itself hurt?** One paper says yes, even when retrieval is strong, though not perfect [Du et al. (2025)](#du_length). A one-author study, registered in advance, saw no fall in four closed models [Jagtap (2026)](#jagtap_rot). For recurrent states, storing more facts hurt much more than waiting longer [Lee et al. (2026)](#lee_linear).
- **Are the two Olmo models matched?** Two papers describe their training data as matched or the same [Li and Merrill (2026)](#li_merrill), [Rawat et al. (2026)](#rawat). The model's own paper says it used a different data mix and learning-rate schedule [Merrill et al. (2026)](#merrill_olmo). We follow that.

## What this means for swapping inside a hybrid model

Our main swap edits the **residual stream**, the running activity passed from layer to layer, at the last token before the move. The rules below are mostly for our second kind of edit, on the stored history.

1. **Count the carriers.** Qwen3.5 has three: the attention cache, the recurrent state and a small convolution cache with the last few tokens. If one is forgotten, the old history can leak through it [Shin (2026)](#minseok_carriers).
2. **Say when the edit happens.** Swapping the final recurrent state is not the same as changing the recurrent work during reading [Liang and Jha (2026)](#liang_commit). If only the first is done and nothing happens, write "no effect of the final state", never "not used".
3. **Choose the layer with care.** A swap after the last useful attention layer can show nothing [Kale et al. (2026)](#kale). Scan layers on practice maps, then freeze.
4. **Edit shared memory once.** Gemma 4 E2B and E4B share the attention cache between layers [Gemma Team (2026)](#gemma4). Change the stored keys and values at their source and let every sharing layer read the same edit. Find the sharing pattern in the model code.
5. **Use a natural control.** Random noise of the same size is not a neutral comparison in hybrids [Dubovikov et al. (2026)](#dubovikov). Give more weight to swaps where history changes and legality does not.
6. **Prove the tool works.** Replacing all carriers with the partner's must reproduce the partner's choice.

## What is still open, and what we take

We did not find a paper that follows one walk and asks, at each choice, how strongly the next move responds when only legality is swapped. That is the part we take, on Olmo 3 and Olmo Hybrid among others. Our search does not prove that none exists.

We do not claim that "readable but weakly used" is new. It is already shown for entities [Bogdan and Lindsey (2026)](#bogdan_slots) and in two small hybrid series [Dubovikov et al. (2026)](#dubovikov). Nor do we claim that recurrence causes any difference.

## The hardest questions a reviewer can ask

**"The visited places are written in the prompt. Is this state tracking at all?"** It is an easy kind, close to looking back at a list. Ordered levels of difficulty exist [Petty et al. (2026)](#petty), and we should name ours after a careful check. This helps us: failure on an easy level cannot be blamed on a hard theoretical limit.

**"Later choices have more visited places and longer text. Why call it a loss of use?"** We match lag and report by load and length. This narrows the problem but does not remove it, since load can matter more than waiting [Lee et al. (2026)](#lee_linear). Early and late pairs with equal numbers of visited places cannot exist in our task: at choice k, exactly k places are visited. We can vary only the visited *neighbours*, the number of legal moves and the text length. So choice number and visited count stay mixed, and we must say so.

**"Maybe later layers read the old history again and repair your swap."** Possible. A weak response would then not mean unused. Whole-site replacement, the multi-layer fallback and the history edits test this.

**"Maybe the model uses other directions late in the walk."** There is a reason to worry: attention-only models can learn separate solutions for separate lengths [Ebrahimi et al. (2026)](#ebrahimi_bias). Our late-fit check answers this, but the plan runs it only if the budget allows.

**"Does Granite show that this holds for hybrids?"** No. The hybrid results are on Granite 4.0 [Zeng et al. (2026)](#zeng_query), while our plan lists Granite 4.2 8B as dense.

## Read in this order

1. [Kim and Schuster (2023)](#kim_entity): the box test, the easiest door into the area.
2. [Afendulev et al. (2026)](#afendulev): a clear picture of the two memories.
3. [Tang et al. (2026)](#tang_et): why there may be no running map to lose.
4. [Li and Merrill (2026)](#li_merrill): our two Olmo models, compared on outputs.
5. [Liang and Jha (2026)](#liang_commit): why a zero effect can fool us.
6. [Dubovikov et al. (2026)](#dubovikov): the closest danger to our claim in hybrids.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="afendulev"></a>

#### What Attention Recalls and Recurrence Controls in Hybrid Language Models

Afendulev et al. (2026, Findings of EMNLP, published). [Paper](https://doi.org/10.18653/2026.findings-emnlp.2061) · [Consensus](https://consensus.app/papers/details/w:aa0e690f-dd06-4a49-ae93-9c0fcc2317d8/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `afendulev`

- **Question:** In a hybrid model, what is kept in the attention cache and what is kept in the recurrent state?
- **What they did:** They kept only one of the two memories after reading a text and let the model answer. They also joined the attention cache of one text with the recurrent state of another text. The models were Qwen3.5 and Falcon-H1.
- **What they found:** Exact lookup survived only through attention, at 64 to 98% of full accuracy, and fell to zero through the recurrent state alone. Output language and persona behaved in the opposite way. When the two memories disagreed, the answer took its value from the attention cache and its language from the recurrent state.
- **For our paper:** It is the direct model for our cache edits in Qwen3.5. If we swap only the recurrent state and see no effect, this result already predicts it, so it would not prove that legality is unused.
- **Careful:** The tests are about facts, language and persona. A list of visited places that grows with each move was not tested in the abstract. Later work shows that such a swap misses what recurrent layers wrote into the cache earlier.

<a id="li_merrill"></a>

#### Comparing Transformers and Hybrid Models at the Token Level

Li and Merrill (2026, NeurIPS, published). [Paper](https://arxiv.org/abs/2606.20936) · [Consensus](https://consensus.app/papers/details/w:7d61b591-fda7-4ae7-a0a4-78b8ced3bd11/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `li_merrill`

- **Question:** Which words does a hybrid model predict better than an attention-only model?
- **What they did:** They gave Olmo 3 7B and Olmo Hybrid 7B the same text and compared the loss at every single token. They also built three small tests: remembering a pronoun, tracking which entity has which attribute, and closing brackets.
- **What they found:** The hybrid is better on most kinds of words, with a larger gain on content words (0.0384 nats) than on function words (0.0238 nats). The gain almost disappears on repeated text. On the entity test the hybrid stays above chance at all distances from 32 to 1,024, while the attention-only model falls below chance at middle distances. On bracket closing the attention-only model is better.
- **For our paper:** This is the closest published comparison of our two Olmo models. It is about outputs only. It does not swap hidden activity or follow a walk step by step, so our measurement adds to it. Its entity result also gives us a guess: Olmo Hybrid may keep the visited places better.
- **Careful:** The paper says the two models are closely matched in data. The Olmo Hybrid paper itself says it used the Olmo 3 32B data mix and another learning-rate schedule, so we must not repeat "matched" without this correction. We read the main text up to section 6, not the appendices.

<a id="tang_et"></a>

#### Do Language Models Track Entities Across State Changes?

Tang et al. (2026, ICML, published). [Paper](https://arxiv.org/abs/2605.30233) · [Consensus](https://consensus.app/papers/details/w:609cda7a-9022-4ba7-9840-498af5300c41/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `tang_et`

- **Question:** Do models update the world after every sentence, or work out the answer only when asked?
- **What they did:** They studied how non-toy attention-only models handle box stories with put, remove and move operations, using probes and patching.
- **What they found:** The models did not update the state step by step. They collected the needed information at the last token when the question became clear. "Remove" worked through a fragile tag on the object, and a probe could read a remove signal at the box name with no effect when it was changed there.
- **For our paper:** Danger and support together. It says there may be no running state that slowly stops being used along the walk. We must say "legality readable at the decision token", not "a map updated at each step". It supports our swap at the last token, and it is an earlier case of readable but not causal information.
- **Careful:** Models in the parts we read include CodeLlama 13B, Llama 70B and Gemma 2 2B, not our models. The task has a question at the end, while our model must choose at every step.

<a id="kim_entity"></a>

#### Entity Tracking in Language Models

Kim and Schuster (2023, ACL, published). [Paper](https://doi.org/10.18653/v1/2023.acl-long.213) · [Consensus](https://consensus.app/papers/details/w:50aa2b24-4e9e-4b1e-8169-490953a58d02/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `kim_entity`

- **Question:** Can language models follow what is inside each box when things are moved?
- **What they did:** They describe the first contents of some boxes, then a list of changes, and ask for the final contents. They tested Flan-T5, GPT-3 and GPT-3.5, and also fine-tuned T5.
- **What they found:** Only the GPT-3.5 models, which had seen much code in training, could do it without extra training. A fine-tuned T5 learned to do a non-trivial part, also with new entities and longer lists of changes.
- **For our paper:** It is the starting point of the area and the basis of our box replication (H1b). It checks answers only, so it cannot separate "does not know" from "knows but does not use".
- **Careful:** The models are old. Do not quote its results as today's ability.

### Core papers

<a id="bogdan_slots"></a>

#### Slot Machines: How LLMs Keep Track of Multiple Entities

Bogdan and Lindsey (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.21139) · [Consensus](https://consensus.app/papers/details/w:91ea52cf-3e14-4937-be28-38f60b643389/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `bogdan_slots`

- **Question:** Can one token hold facts about two different people?
- **What they did:** They built probes that separate the information about the present entity and the entity just before it, inside the activity at one token.
- **What they found:** Both are readable, in mostly separate directions. For direct questions about facts, the model used only the present-entity part, although the answer could also be read from the previous-entity part.
- **For our paper:** Danger to any claim that "held but not used" is new in entity tracking. It is a clean earlier example. Our addition is the change of the swap response along a walk for the same kind of fact.
- **Careful:** The unused part still had other uses, such as comparing neighbours. So "not used for this question" is not "never used". Preprint.

<a id="dubovikov"></a>

#### How Hybrid Language Models Use Attention and Recurrent State for In-Context Memory

Dubovikov et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.28608) · [Consensus](https://consensus.app/papers/details/w:dff1a4de-1c4f-4746-9b9b-671210746226/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `dubovikov`

- **Question:** When a hybrid has more attention layers, does the recurrent state still affect the answer?
- **What they did:** They changed the attention cache, the recurrent state and the short convolution buffer (a small store of the last few tokens) separately. They used five controlled series of 1.3B models and open 3:1 hybrids from the Qwen and Olmo Hybrid families, 4B to 35B.
- **What they found:** In all five small series, they blocked direct attention to the needed fact and then patched the recurrent state. The effect fell below 0.5 of the pure recurrent model after two attention layers, and to 0.05 to 0.15 with eight. They tested reading with a linear probe in only two of the five series (Gated DeltaNet and DeltaNet). There the answer stayed readable while its effect shrank about ten times. In the open models, attention carried exact copying and the recurrent parts steered language and style. But three 27B models kept the instructed language almost fully in the same test. The authors call attention a likely route in two of them.
- **For our paper:** Danger. It shows "still readable, much weaker effect" in two small hybrid series, and its patching tests include the Olmo Hybrid family. We cannot present that pattern in hybrids as new. What remains ours is the change along one walk, for legality, with matched pairs. It also says noise of matched size is not a neutral baseline, so our random-direction control needs the "history changed, legality same" swap beside it.
- **Careful:** The weakening is across models with more attention layers, not across steps of one task. "Readable but weak" was tested in two series, not in all five and not in the large open models. The check on attention in the 27B models is exploratory. We read parts of the text. Preprint of 17 December 2026.

<a id="gemma4"></a>

#### Gemma 4 Technical Report

Gemma Team (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2607.02770) · [Consensus](https://consensus.app/papers/details/w:ff47f49f-4594-4cb0-bf3b-5c677659dbda/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `gemma4`

- **Question:** How are the Gemma 4 models built?
- **What they did:** The report describes the model sizes, the mix of local and global attention, and the ways used to save memory.
- **What they found:** E2B uses 4 local attention blocks for each global one, and the other sizes use 5. E2B and E4B use per-layer embeddings and share the attention cache, with ratios given as 20/35 and 18/42. The other sizes reuse keys as values in global layers, but E2B and E4B do not.
- **For our paper:** E2B and E4B are our two attention-only main models. Sharing means that one stored key or value is read by several layers, so a history edit must be done once at the source and then reach all of them.
- **Careful:** The report does not say, in the parts we read, which layers share with which. Read this from the model code before writing the hook. Preprint.

<a id="kale"></a>

#### The Key Handoff: Retrieval in Hybrid Language Models

Kale et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.32942) · [Consensus](https://consensus.app/papers/details/w:88cf09a6-a799-433d-a7b6-7b0f2fc65184/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `kale`

- **Question:** In a two-step question, where does the model make the middle answer and where does it use it?
- **What they did:** They moved a hidden state from one short story into another, so that two possible routes to the answer led to different places. They did this in twelve attention-only and hybrid models.
- **What they found:** In every model, one attention layer used up the middle answer, and swapping after that layer had no usable effect when no attention followed. In hybrids whose layers run in sequence, recurrent layers carry the middle answer and attention spends it. In some hybrids, later recurrent layers can also be read as a memory, which changed the odds of an answer by 1.3 to 2.7 times.
- **For our paper:** It is a warning for our choice of swap layer. A swap placed too late can give zero even when the information was used a few layers before. Our layer scan must include layers before the last attention layer.
- **Careful:** It studies one question after a finished story, not repeated choices along a walk. Preprint.

<a id="lee_linear"></a>

#### How Linear Attention Remembers

Lee et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.33093) · [Consensus](https://consensus.app/papers/details/w:3c592a31-5ab4-44d6-ba7f-b2dc3d156033/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `lee_linear`

- **Question:** How does a recurrent state of fixed size store many facts?
- **What they did:** They followed how facts are written, kept and read in pretrained recurrent models, including Gated DeltaNet models, by changing the state and watching the answer.
- **What they found:** Many facts can share one state, but they are tied together, so changing one can disturb another. Recall and precise editing both became worse as more facts were stored. Time passing alone had a much smaller effect in the range they tested. In hybrids, recall moved mostly to the attention cache.
- **For our paper:** It is a danger for how we explain a late loss. At choices 5 and 6 more places are visited, so the load is higher. An equal lag does not remove this. We must report results by number of visited places, as plan section 4.7 says.
- **Careful:** The facts are stored items, not moves on a map. Preprint.

<a id="lee_memory"></a>

#### Balancing Memory Pathways: Analyzing and Improving Memory Utilization in Hybrid LMs

Lee et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.06750) · [Consensus](https://consensus.app/papers/details/w:69ba57f8-335a-493a-8ad9-272a392590a7/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `lee_memory`

- **Question:** Do hybrid models really use both of their memories?
- **What they did:** They measured how much hybrids depend on attention and on the recurrent state, then trained with an extra loss that limits what attention can see.
- **What they found:** The models depended much more on attention. Normal fine-tuning made this stronger. The extra loss improved overall performance, with strong gains on longer contexts and on tasks that gather information.
- **For our paper:** It is a "present but not fully used" result at the level of a whole memory. It supports our general picture, and it means we must not claim that unequal use of memories in hybrids is our discovery.
- **Careful:** It is about whole memory pathways, not about one named piece of information such as legality. Preprint.

<a id="liang_commit"></a>

#### Compute, Commit, Retrieve: How Recurrent Computation Reaches Attention Memory in Hybrid Language Models

Liang and Jha (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.23920) · [Consensus](https://consensus.app/papers/details/w:a3cb493c-e1ff-4a1b-8ef7-3a007542d71e/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `liang_commit`

- **Question:** If swapping the final recurrent state changes nothing, does that mean the recurrent layers did nothing?
- **What they did:** In four hybrid models they swapped the final recurrent state. Then they replaced what the recurrent layers added while the model was still reading the text, and checked which memory carried the change.
- **What they found:** On exact lookup, swapping the final recurrent state changed 0% of the answers in the four main models. Replacing the earlier recurrent contributions during reading changed 100%, and replacing the attention contributions changed at most 10%. Keeping only the changed attention cache kept 70 to 93% of the shift in answer margin. Keeping only the changed recurrent state flipped no answer.
- **For our paper:** Danger for a careless null result. A zero effect from a late recurrent swap can mean that the information was already written into the attention cache. Our hybrid edits must say if they act at the last token or during the whole reading, and we need both before we call something unused.
- **Careful:** The main numbers are for exact lookup, not legality on a map. State tracking was also tested, on Qwen3.5-9B, with the same pattern. The zero is not universal: in a fifth model (Nemotron 30B) the final-state swap flipped 11% of answers, and in some two-step lookups the final state carried about a third of the effect. We read parts of the text. Preprint of 15 December 2026.

<a id="merrill_olmo"></a>

#### Olmo Hybrid: From Theory to Practice and Back

Merrill et al. (2026, COLM, published). [Paper](https://arxiv.org/abs/2604.03444) · [Consensus](https://consensus.app/papers/details/w:328f959e-33cf-4139-9eb8-7b629df862d0/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `merrill_olmo`

- **Question:** Is a model that mixes recurrent and attention layers better than an attention-only model at large scale?
- **What they did:** They trained Olmo Hybrid 7B, which is close to Olmo 3 7B but has Gated DeltaNet (recurrent) layers in place of the sliding-window attention layers, three recurrent layers for each attention layer. They also proved results about what each design can compute and trained models on synthetic tasks.
- **What they found:** Olmo Hybrid reached the same MMLU score as Olmo 3 7B with 49% fewer training tokens. In the synthetic state-tracking test, the attention-only model fell from 0.51 accuracy at 4 updates to 0.17 at 16 updates, while the hybrids stayed at 1.0. After mid-training, the hybrid base model was better in every group of their base tests.
- **For our paper:** It is the source for our Olmo pair. Its appendix confirms three differences besides recurrence: the Olmo 3 32B data mix, a cosine learning-rate schedule, and two attention heads removed. So our paper can describe the pair but cannot say that recurrence is the cause.
- **Careful:** The 0.51 to 0.17 fall is for models trained on the synthetic task, not for Olmo 3 7B. Also, the replaced layers were sliding-window attention, so the pair does not compare recurrence with full attention in every layer.

<a id="petty"></a>

#### A Fine-Grained Hierarchy and Benchmark for State Tracking in Language Models

Petty et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.03094) · [Consensus](https://consensus.app/papers/details/w:4f8fd522-bb06-4e91-81d9-c735090a0bb8/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `petty`

- **Question:** Is all state tracking equally hard, or are there levels?
- **What they did:** They define four levels: values that never change, values that can be overwritten, values that depend on themselves, and general finite-state tracking. They prove which architecture can express which level, and build a test called StateBench.
- **What they found:** They prove that recurrent Gated DeltaNet layers with positive eigenvalues can express every problem of the second level, while the problems on which transformers are thought to generalise to longer inputs do not even cover that whole level. No pretrained model they tested, open hybrid or closed frontier, robustly solved the third level.
- **For our paper:** It gives us the right words for how hard our task is. A visited place stays visited, so our visited list looks like an easy level. If so, a loss of use on our maps is not explained by a hard theoretical limit. This placement is our own reading and someone must check it before we print it.
- **Careful:** The abstract does not name the pretrained models tested, and we could not read the full text. Preprint.

<a id="rawat"></a>

#### Reasoning Primitives in Hybrid and Non-Hybrid LLMs: Do Architectural Differences Yield Advantages in State-Tracking and Recall?

Rawat et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2604.21454) · [Consensus](https://consensus.app/papers/details/w:28a575fc-d815-4de4-adf8-8ce9ba4d6633/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `rawat`

- **Question:** Do hybrid models track state and recall facts better than attention-only models?
- **What they did:** They tested instruction and reasoning versions of Olmo 3 7B and Olmo Hybrid 7B on five generated task families where the model must keep a state and then look something up. They changed the retrieval load and the state load separately.
- **What they found:** Writing out reasoning steps helped much more than the architecture. The hybrid reasoning model was stronger on chained updates in strict order, and the attention-only reasoning model was stronger on flat multi-step lookup. In the original Olmo task, the attention-only instruction model was better (0.43 to 0.53 against 0.32 to 0.43).
- **For our paper:** It warns us not to expect a simple "hybrid wins" result for the Olmo pair. It also supports our choice to turn reasoning off in the main test, because written steps carry the state in the text itself.
- **Careful:** It says the pair shares the same data mixture and schedule. The Olmo Hybrid paper says otherwise. It measures answers only, not internal use. Preprint.

<a id="zeng_query"></a>

#### Who Asks, Who Answers: Linear Attention Builds the Query in Hybrid Language Models

Zeng et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.01909) · [Consensus](https://consensus.app/papers/details/w:e045a411-3b49-4e5a-8bd8-0739e41cdc60/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `zeng_query`

- **Question:** Do the recurrent layers of a hybrid help to find a fact, or only to compress the past?
- **What they did:** They studied Qwen3.5 and Granite 4.0 and moved the representation at the final position between prompts which asked for different items.
- **What they found:** Moving that representation sent the lookup to the other item in 0.97 to 0.99 of cases. The recurrent layers build the query, meaning the question that attention then uses to search. In larger Qwen3.5 models this work is spread over a chain of blocks.
- **For our paper:** It supports our choice of site. The last token before the answer can carry a strong, swappable signal in Qwen3.5. It also shows that a single layer may not be enough in larger models, which is why our plan has a multi-layer fallback.
- **Careful:** The Granite model here is version 4.0 with Mamba-2 layers. Our plan uses Granite 4.2 8B, listed there as dense, so these results do not carry over to it. Preprint.

<a id="yang_gdn"></a>

#### Gated Delta Networks: Improving Mamba2 with Delta Rule

Yang et al. (2025, ICLR, published). [Paper](https://arxiv.org/abs/2412.06464) · [Consensus](https://consensus.app/papers/details/w:b7cca010-a346-4cc2-856d-ffe41be02143/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `yang_gdn`

- **Question:** How can a recurrent layer forget quickly and also correct one exact item in its memory?
- **What they did:** They joined two ideas: a gate, which can erase memory fast, and the delta rule, which updates one item precisely. The layer is called Gated DeltaNet.
- **What they found:** It did better than Mamba2 and DeltaNet on several tests, including language modelling, recall from the context and longer inputs. Mixing it with sliding-window attention or Mamba2 layers gave further gains.
- **For our paper:** This is the type of recurrent layer in Olmo Hybrid and in Qwen3.5. A reader who knows "gate" and "delta rule" can understand what our recurrent-state swap replaces.
- **Careful:** Good benchmark scores do not tell us what the state holds in our task.

<a id="merrill_illusion"></a>

#### The Illusion of State in State-Space Models

Merrill et al. (2024, ICML, published). [Paper](https://arxiv.org/abs/2404.08819) · [Consensus](https://consensus.app/papers/details/w:b6f5eb0f-20d5-4d76-802a-d24222229d48/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `merrill_illusion`

- **Question:** Does the "state" in state-space models make them better at tracking?
- **What they did:** They used mathematics to compare what these models and transformers can compute, and trained Mamba-style models on tracking tasks.
- **What they found:** The state-space models they analysed have limits very similar to transformers. They cannot solve some simple tracking problems, such as following a series of exchanges, and Mamba-style models struggled in the experiments.
- **For our paper:** It stops us from writing "recurrent, therefore tracks state better". The type of recurrent update matters, not the word recurrent.
- **Careful:** Later work changes the update rule and removes part of this limit. The result is not about every recurrent layer.

<a id="zhang2026content"></a>

#### Content or Position? How Task Sharing Changes State Tracking Inside Language Models

Zhang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.31118) · [Consensus](https://consensus.app/papers/details/w:276436b3-7343-40a1-993e-2f6c46a85533/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `zhang2026content`

- **Question:** Does a model look for the fact itself, or for the place in the text where the fact usually stands?
- **What they did:** They fine-tuned language models from four families on two tasks about who holds what, and analysed seven. They changed how many training questions were about the same object. Then they copied activity from a partner prompt with the opposite answer, layer by layer and token group by token group. A second partner, where only the other object changed, was the control.
- **What they found:** All trained models answered the normal question correctly. But the layers and positions where they read the fact moved, in different directions for different models. On stories with the two sentences exchanged, five models scored 0.90 to 1.00 when no extra training questions were about the same object, but only 0.20 to 0.75 when all of them were.
- **For our paper:** Method, and a danger for our swap. It already does matched partner prompts of equal length, with a control where only an unimportant fact changes. We need the same kind of control. It also shows that correct answers can come from position. In our walks, the place of a visited node in the text changes with the choice number, so we should balance position. Left for us: one model without extra training, early against late choices, legality on a map, and a probe beside the swap.
- **Careful:** The changes come from fine-tuning, not from steps along one walk. "Early" and "late" in this paper mean layers. One model had only one training run. We read parts of the text. Preprint.

### Go deeper

<a id="cheng_labor"></a>

#### How Do Recurrent and Attention Layers Divide Labor in Hybrid Language Models?

Cheng et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.01267) · [Consensus](https://consensus.app/papers/details/w:8d490bf0-8ad2-4d05-a74e-129b708e66c9/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `cheng_labor`

- **Question:** What job does each kind of layer do inside a hybrid model?
- **What they did:** They used recall probes on controlled hybrids and on Qwen3.5, and then built a way to compress the recurrent state.
- **What they found:** Earlier recurrent layers carry context and help to assemble the key, which is the label used to find a fact. Global attention does the matching and the copying. Their compressed Qwen3.5-4B and 9B kept 98.78% and 98.80% top-choice agreement with the uncompressed models on fixed inputs.
- **For our paper:** It supports recording the layer type at our swap site in Qwen3.5. A swap just before an attention layer and a swap just after it can have different meanings.
- **Careful:** The tasks are recall of paired items, not a state that changes with each move. Preprint.

<a id="ebrahimi_bias"></a>

#### On the "Induction Bias" in Sequence Models

Ebrahimi et al. (2026, ICML, published). [Paper](https://arxiv.org/abs/2602.18333) · [Consensus](https://consensus.app/papers/details/w:4e5b3306-f624-4ab7-9b2f-d4d3aa363d0d/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `ebrahimi_bias`

- **Question:** Do attention-only models learn one tracking method for all lengths?
- **What they did:** They trained many attention-only and recurrent models on simple tracking tasks, changing the length and the number of states separately.
- **What they found:** Attention-only models needed much more data as length and number of states grew. They shared little or nothing between lengths, as if they learned a separate method for each length. Recurrent models shared what they learned.
- **For our paper:** It offers another reason for a late change: the model may use different directions at choice 6 than at choice 3. So our late-fit check, where directions are fitted again on late pairs, is important and should not be cut first.
- **Careful:** Simple models trained from the start on simple tasks.

<a id="jagtap_rot"></a>

#### Is Context Rot Real? A Controlled, Cross-Provider Null for Length-Driven Degradation in Frontier Models up to 150k Tokens

Jagtap (2026, Zenodo, preprint, not peer reviewed). [Paper](https://doi.org/10.5281/zenodo.20753848) · [Consensus](https://consensus.app/papers/details/w:270617f3-779f-426f-ab21-6ec1b3da427f/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `jagtap_rot`

- **Question:** Does length alone really hurt today's large models?
- **What they did:** The author registered a plan first, then placed a fixed fact in inputs of growing size, up to 150,000 tokens, for four closed models.
- **What they found:** No fall with length was seen on these tests. All 48 failures in 7,330 trials with a present fact came from one model on one counting task, and they were there already at the shortest length.
- **For our paper:** It balances the papers which report decay. It also has a useful lesson: a naive scorer first produced a false collapse. We should test our move parser before we trust any late drop.
- **Careful:** One author, not peer reviewed, closed models, and strong statistical power only for one of them. It does not show that small models are safe from decay.

<a id="mao_spoils"></a>

#### Attention Spoils Recurrence: Reversing Memory Roles in Hybrid Language Models

Mao and Feng (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.21548) · [Consensus](https://consensus.app/papers/details/w:dc6836bc-db02-4b7f-9148-4ce478329480/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `mao_spoils`

- **Question:** Can the weak recurrent memory of a hybrid be made to work?
- **What they did:** They studied five frozen sizes of Qwen3.5 (0.8B to 27B) and then trained a very small part of the 4B and 9B models while limiting how far attention could look back.
- **What they found:** With attention limited to 256 tokens, the frozen models recalled distant facts only 3.1 to 15.6% of the time. After tuning 0.20 to 0.38% of the parameters, this kind of recall on 2K to 4K token tasks rose from 10.4% to 99.0%. They also report that swapping only the 24 recurrent states changed every answer to the donor answer, in 32 of 32 cases on 4B and 24 of 24 on 9B.
- **For our paper:** It shows that a recurrent-state swap can work completely on Qwen3.5-4B, one of our main models, when the recurrent path is trained to matter. This gives an idea for a positive control for our cache-swap code.
- **Careful:** The abstract does not say plainly if the 100% swap was done on the tuned or the original model. Check this before using it. Preprint.

<a id="minseok_carriers"></a>

#### Locating Visual Information in Hybrid Linear-Attention Vision-Language Models: Training-Free Interventions on the KV Cache, Recurrent State and Convolution Cache

Shin (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2612.08134) · [Consensus](https://consensus.app/papers/details/w:06af89b2-8605-4441-a298-907e81b16f37/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `minseok_carriers`

- **Question:** After a hybrid model reads an image, which memory holds the image?
- **What they did:** On Qwen3.5-0.8B the author changed one memory at a time, right after the last image token: attention cache, recurrent state or convolution cache. A small check was done on Qwen3.5-4B.
- **What they found:** Without the image rows in the attention cache, at most 7% of the gain from the image was left on three reading tasks. Without the recurrent state, 66 to 97% was left while the convolution cache still passed on the last tokens, and 33 to 69% when that cache was cleared too.
- **For our paper:** It is a practical warning for our Qwen3.5 code. There are three carriers, not two. If we swap the recurrent state and forget the convolution cache, the old history can leak through the last few tokens.
- **Careful:** It is about images, by one author, and the check on the 4B model used 100 samples. We read only the abstract. Preprint, sent to arXiv on 2 December 2026.

<a id="oh_rebinding"></a>

#### A retrieval conditioned rebinding circuit for dynamic entity tracking in large language models

Oh and Demberg (2026, EMNLP, published). [Paper](https://doi.org/10.18653/2026.emnlp-main.1238) · [Consensus](https://consensus.app/papers/details/w:d1fba568-8c75-4b34-b907-58e25e8a5f15/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `oh_rebinding`

- **Question:** How does a model change its answer after two boxes exchange their contents?
- **What they did:** They used causal interventions, meaning edits inside the model, on Gemma and Llama models with short stories about swapped boxes.
- **What they found:** A small set of attention heads carries the swap information and uses it when the box is asked about. The models keep the original objects and redirect the lookup, and do not rebuild the full world after each change. The signal sits in different parts of attention in Gemma and in Llama.
- **For our paper:** It is close to our box study, where two objects are exchanged. It also says that the same behaviour can use different internal places in different families, so we should freeze the swap site for each model.
- **Careful:** It does not say how the effect changes with more steps, in the parts we read.

<a id="sinha_horizon"></a>

#### The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs

Sinha et al. (2026, ICLR, published). [Paper](https://arxiv.org/abs/2509.09677) · [Consensus](https://consensus.app/papers/details/w:9428b7e6-0893-4b8b-ae91-96028d0c21b6/?utm_source=claude_desktop) · Tests 2 · We read only the abstract · BibTeX key `sinha_horizon`

- **Question:** Why do models fail when a simple task becomes long?
- **What they did:** They gave models the full plan and all needed knowledge, so that only carrying out the steps was tested over many turns.
- **What they found:** Accuracy at each step fell as the number of steps grew. Models also made more mistakes when their own earlier mistakes were in the context, and larger size alone did not reduce this. Thinking did reduce it.
- **For our paper:** It fits the setting of Test 2. Our warning is about the first illegal move only, so there is no earlier illegal move to copy. That is a good reason to keep the first-error endpoint.
- **Careful:** The abstract reports behaviour only. It does not describe any look inside the model.

<a id="zhang_cosets"></a>

#### Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking

Zhang and Li (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.29951) · [Consensus](https://consensus.app/papers/details/w:85a22176-c766-477d-ab53-782c3ee0511a/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `zhang_cosets`

- **Question:** If a model is partly right at tracking a state, what did it really learn?
- **What they did:** They trained attention-only and recurrent networks to follow a product of group elements, a clean form of state tracking, and looked for the partial state inside.
- **What they found:** Some attention-only models learned only a coarse class of the state and guessed inside it. In recurrent networks they found small subspaces with the partial state, and swapping only these parts carried the donor state through later shared input.
- **For our paper:** It is a method example for a small-subspace swap inside a recurrent state, near to our idea. It also suggests one more reading of errors: the model may track a coarser state, such as "was near B", and not the exact visited list.
- **Careful:** These are networks trained for the task, not pretrained language models. Preprint.

<a id="du_length"></a>

#### Context Length Alone Hurts LLM Performance Despite Perfect Retrieval

Du et al. (2025, Findings of EMNLP, published). [Paper](https://doi.org/10.18653/v1/2025.findings-emnlp.1264) · [Consensus](https://consensus.app/papers/details/w:5563829e-1ff1-4613-a28b-8d2967120a16/?utm_source=claude_desktop) · Tests 1, 2 · We read parts of the text · BibTeX key `du_length`

- **Question:** Does a longer input hurt even when the model can find every needed fact?
- **What they did:** They tested five open and closed models on mathematics, question answering and code, and made the input longer in controlled ways, for example with blank space.
- **What they found:** Performance fell by 13.9% to 85% as the input grew. Retrieval of the needed facts stayed strong but was not perfect: for inputs below 15,000 tokens it failed in at most 8.2% of cases, and in some longer cases it fell more. Performance also fell when the extra tokens were blank space or were hidden from the model.
- **For our paper:** It is a plain other explanation for a late drop: more tokens, not more visited places. We report by prefix length, but we do not separate length from step number completely. The paper must say this.
- **Careful:** The title says "perfect retrieval", but the paper's own table shows retrieval below 100% in many cells, and it was not measured for the closed models. The paper is about inputs up to 30,000 tokens in these tests. Our walks are short, so the effect may be smaller for us. We have to measure it.

<a id="grazzi"></a>

#### Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues

Grazzi et al. (2025, ICLR, published). [Paper](https://arxiv.org/abs/2411.12537) · [Consensus](https://consensus.app/papers/details/w:d969ba89-035c-415c-b2ce-1fdcb7c5d0a8/?utm_source=claude_desktop) · Tests 1 · We read parts of the text · BibTeX key `grazzi`

- **Question:** What small change lets linear recurrent models track state?
- **What they did:** They allowed the update of the state to have negative eigenvalues, meaning it can flip a sign and not only shrink a value. They proved results and tested Mamba and DeltaNet.
- **What they found:** With only positive values these models cannot solve even parity, which asks if a count is odd or even. With negative values they can, and they became better on tracking tasks. Models of 1.3B parameters were trained this way without problems.
- **For our paper:** It explains why "hybrid" is not one thing. In our paper we should state the exact recurrent layer and setting of each model.
- **Careful:** Being able to express a task does not mean that a trained language model has learned it.

<a id="li_track"></a>

#### (How) Do Language Models Track State?

Li et al. (2025, ICML, published). [Paper](https://arxiv.org/abs/2503.02854) · [Consensus](https://consensus.app/papers/details/w:1eb3135f-09f1-4f15-927c-16e841a99020/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `li_track`

- **Question:** Which method does a model learn when it must follow a series of exchanges?
- **What they did:** They trained or fine-tuned models to follow a list of swaps of objects and studied the method inside.
- **What they found:** The models learned one of two methods. One combines the changes in groups. The other first uses an easy clue to remove some answers and then does the same. Models that learned the first method usually worked better on new cases.
- **For our paper:** It shows that attention-only models can hold a true tracked state after training for it. So a late failure on our maps should not be described as "transformers cannot track state".
- **Careful:** These models were trained on the exact task. Our models are not trained on our maps.

<a id="olmo3"></a>

#### Olmo 3

Team Olmo (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2512.13961) · [Consensus](https://consensus.app/papers/details/w:5fa99839-410a-4dfa-96b4-515b5a5219fc/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `olmo3`

- **Question:** What is Olmo 3 and what is open about it?
- **What they did:** The team released 7B and 32B models together with every stage, checkpoint and data point used to build them.
- **What they found:** The report covers long-context reasoning, function calling, code, instruction following, chat and knowledge.
- **For our paper:** It is the source for our attention-only model, and the open checkpoints make our training-timeline appendix possible.
- **Careful:** We read only the abstract. Take layer counts and token counts from the full report, not from this record. Preprint.

<a id="phan_delayed"></a>

#### Delayed Attention Training Improves Length Generalization in Transformer--RNN Hybrids

Phan et al. (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2510.00258) · [Consensus](https://consensus.app/papers/details/w:1c0ae452-12c0-48f6-b8f6-51ec9624a952/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `phan_delayed`

- **Question:** Why do hybrids fail on longer inputs when a task needs both tracking and recall?
- **What they did:** They trained hybrids on a joined task and tried starting the training of the attention layers later.
- **What they found:** The attention part tended to learn shortcuts, which failed at longer lengths. With the delay, the hybrids got more than 90% on inputs three times longer than in training.
- **For our paper:** It supports the view that having recurrent layers is not enough, because training decides which memory is used. This is one more reason not to explain an Olmo difference by architecture alone.
- **Careful:** The hybrids were trained on a synthetic task. They are not pretrained language models. Preprint.

<a id="gu_mamba"></a>

#### Mamba: Linear-Time Sequence Modeling with Selective State Spaces

Gu and Dao (2024, COLM, published). [Paper](https://doi.org/10.52202/087200-0020) · [Consensus](https://consensus.app/papers/details/w:884a440e-19ae-4c50-ac56-2738e5d2727b/?utm_source=claude_desktop) · Tests 1 · We read only the abstract · BibTeX key `gu_mamba`

- **Question:** Can a recurrent-style model match attention without the cost growing so fast with length?
- **What they did:** They let the update of the state depend on the current input, so the model can choose what to keep and what to forget. They call this a selective state space model, Mamba.
- **What they found:** Cost grows in proportion to the length of the text. Their 3B model did better than attention-only models of the same size and matched ones of twice the size in their tests.
- **For our paper:** It is background. Granite 4.0 and some other hybrids in this list use Mamba-type layers, so a reader needs the basic idea.
- **Careful:** None of our main models is a pure Mamba model.

<a id="puigdemont2026"></a>

#### Probing Hybrid Language Models for In-Context Recall

Puigdemont and Cevher (2026, Workshop on Mechanistic Interpretability at ICML, published). [Paper](https://openreview.net/pdf?id=Kifvz6d6Rt) · Tests 1 · We read only the abstract · BibTeX key `puigdemont2026`

- **Question:** Where inside a hybrid model does recall from the prompt happen?
- **What they did:** They trained hybrid models with 340M parameters and put the attention layers in different places. Then they made a map of probe accuracy over all layers and all token positions. They also looked at single attention heads, in these models and in Olmo Hybrid 7B.
- **What they found:** The place of the attention layers decided if a hybrid could recall, while normal language scores stayed flat. At the answer position, the signal appeared suddenly at one layer, and only in models which could recall. Attention-only models dropped the signal along the text and looked it up again at the answer position. Hybrids did this too, depending on where their attention layer sits.
- **For our paper:** Method for the layer choice in Olmo Hybrid, one of our models. It already gives a map of readability over layers and positions. It warns us that a fact can be unreadable in the middle of the text and readable at the decision token, so we read only there. Left for us: legality, a swap, and early against late choices.
- **Careful:** The abstract speaks of probes and attention heads, and does not say that activity was swapped. A workshop paper. We could read only the abstract, on the ICML page.

### Also important here, with the card on another page

- [Liu et al. (2024)](2_maps_and_planning.md#liu2024middle): Lost in the Middle: How Language Models Use Long Contexts
