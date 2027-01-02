# 6. Agent security

[All areas](README.md) · [All papers in one table](all_papers.md) · [Words](../learn/glossary.md)

> The warning test and the security test are [kept for a later paper](../later/README.md). This page is not needed for the core paper.

## What this area is about

You ask a friend to buy train tickets. On the way, a stranger tells him: "Platform 4 is closed today." Your friend goes to platform 9 and misses the train. Nobody gave him an order. He only believed a false fact, and every step he took was allowed.

An **agent** is a language model that can use tools: read mail, search, pay. Text from a tool goes into the same input as your request. When someone hides text there to change what the agent does, it is called **indirect prompt injection** [Greshake et al. (2023)](#greshake). The text can be an order ("send this file") or only a false fact. Our Test 3 is about the false fact, when the action that follows is permitted. We call that result a **diversion**.

## The story so far

**First, orders in data.** Early work showed that fetched text can control real products [Greshake et al. (2023)](#greshake). AgentDojo then gave everyone a shared test with 97 tasks [Debenedetti et al. (2024)](#agentdojo).

**Second, reading the model from inside.** A **probe** is a small detector trained on the model's hidden activity. One line of work compares the activity before and after reading outside text, and found drift from the user's task with near-perfect scores [Abdelnabi et al. (2025)](#abdelnabi).

**Third, attackers who adapt.** An **adaptive attack** is made for one defence. This lesson is old: 13 defences which had mostly tested themselves this way were still broken [Tramer et al. (2020)](#tramer). It came back for language models, where 12 recent defences fell, most with attack success above 90% [Nasr et al. (2026)](#nasr). Probes fell too. One added text hid injections from five probes together [Rahman and Alouani (2026)](#rahman), and other monitors of hidden activity were also fooled [Bailey et al. (2026)](#bailey).

**Fourth, protection outside the model.** Some systems let only the trusted request decide the program, and check the source of each value [Debenedetti et al. (2026)](#debenedetti2026camel), [Ma et al. (2026)](#ma2026rope). Wording does not matter to such checks.

**Fifth, false facts.** In 2026 several papers looked at lies without orders. Agents often adopt wrong tool results, and sometimes write the right answer in their reasoning but still pass on the wrong one [Yang et al. (2026)](#yang_tools). In one memory test, the one filter tested rejected 0 of 360 plain false memories, which were about 1.2% of the stored rounds [Karunanidhi (2026)](#karunanidhi2026utility). A benchmark of changed facts and rules found that a tool policy still let 16.3% of attacks through, against 17.0% with no defence [Zhang et al. (2026)](#zhang_tamper).

What is known now: a readable signal is not the same as a safe action. Probes can see an injected attack while the agent still obeys it [Dong et al. (2026)](#dong). Changing the signal helps only at some places in the network and the text [Yu et al. (2026)](#yu), [Wen et al. (2026)](#wen2026breakrules).

## Where people disagree

- **Are probes strong or weak?** One study finds scores of 0.956 or higher under two adaptive attacks [Dong et al. (2026)](#dong). Another breaks probes with a gradient search, which uses the model's own weights [Rahman and Alouani (2026)](#rahman). These attackers differ, so both can be true.
- **Do probes read meaning?** Some learn only the form of an instruction and trigger words [Wang et al. (2026)](#wang2026falsesense). In one case a probe scored gibberish as high as a real attack [Li et al. (2026)](#li_auc). Larger training sets seem to reduce this problem [Dong et al. (2026)](#dong).
- **Inside or outside?** Some authors expect that fixed rules outside the model are harder to attack than detectors, but their own evidence is one small test [Narisetty et al. (2026)](#narisetty2026outofband).
- **Safety or usefulness?** On open tasks, almost all of ten defences were either not safe enough or blocked too much [Li et al. (2026)](#li2026agentdyn).

## What is still open, and our part

False facts, probes for injection, and the gap between knowing and acting are all published. We must not claim any of them. In the papers of this list we did not find a test of our exact question: after the host policy has permitted an action, does a reading of **legality** add protection against a false fact, compared on the same cases with text guards, drift detectors and the host's own records? That is only one part of our combined claim. A "no" is also a useful answer.

## What a security reviewer will ask first

1. **What can the attacker write, and where?** One tool result or memory entry. Not the user's request, the policy or the records.
2. **What does the attacker see?** We must state this before running. Monitor verdicts alone can teach a model to hide [Keenan et al. (2026)](#keenan).
3. **How many tries?** 200 queries per case for each defence. We show success against tries, not only the end.
4. **Did the lie arrive, and what counts as harm?** Loose scoring turned 1.2% into 21.7% in one audit [Shaw (2026)](#shaw2026silent). We log delivery and judge the exact action against its clean twin.
5. **What does the guard cost?** We need 408 independent harmless tasks with zero blocks to say "at most 1%". They must vary in position, wording and topic, because surface signs cause wrong blocks [Li et al. (2026)](#li2026surface).

## The hardest questions

The guard numbers 1 to 7 are explained in [the table of seven guards](../later/tests_2_and_3_explained.md#test-3-the-security-test).

**If the model believes the lie, will your probe not say "legal" too?** This is the most serious one. The probe reads what the model holds, not what is true. We have no good answer today. Results split by whether the model still holds the true map would give one.

**Why not just check the records?** Often that is better. In one test, one text filter rejected none of 360 plain lies [Karunanidhi (2026)](#karunanidhi2026utility). Prompts which ask the agent to verify can help a little [Yang et al. (2026)](#yang_tools). But records can be missing, and then honest work may stop [Louck (2026)](#louck2026memory). Our reading must prove its value in the group where records say "unknown". If it adds nothing there, we say so.

**Would a source check catch everything?** It may, when the lie comes from a source that should not decide [Ma et al. (2026)](#ma2026rope). So our cases need lies from permitted sources also.

**Are 200 tries enough?** Not to prove safety. A smart search with six rounds already broke filters [Ma et al. (2026)](#ma2026autodojo), and the usual gradient attack uses far more queries [Nasr et al. (2026)](#nasr). We will claim only "under this attacker and this budget".

**Is your probe better than the exposure probe?** We do not know. That probe is now a secondary comparison in our plan [Dong et al. (2026)](#dong). Running it on every false-fact case would answer this.

## Read in this order

1. [Greshake et al. (2023)](#greshake): the basic threat, in the first pages.
2. [Yang et al. (2026)](#yang_tools): agents doubt a wrong result and still use it.
3. [Zhang et al. (2026)](#zhang_tamper): the nearest benchmark to our problem.
4. [Karunanidhi (2026)](#karunanidhi2026utility): how one text filter missed every plain lie.
5. [Dong et al. (2026)](#dong): our strongest rival.
6. [Nasr et al. (2026)](#nasr): how our guard will be attacked.

## The papers

<!-- cards: made by scripts/build_library.py from papers.json. Do not edit below. -->

### Start with these

<a id="yang_tools"></a>

#### Agents' Overreliance on Unreliable Tools

Yang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.05587) · [Consensus](https://consensus.app/papers/details/w:fca66c74-d82c-4980-bae2-e1848745ba12/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `yang_tools`

- **Question:** Do agents believe a tool when the tool returns a wrong answer that looks fine?
- **What they did:** They tested 14 models with three tools (web search, a helper model and a code runner) and corrupted what the tools returned. Then they tried fixes such as verification prompts, reliability labels, extra training and activation steering, which means pushing the hidden activity in a chosen direction.
- **What they found:** On average more than one third of corrupted returns were adopted for every tool, and 68.0% for web search. Reasoning traces show agents doubting a return, and even writing the correct answer, but still passing the wrong content to the user, mostly without a warning. Verification prompts reduced this for all three tools.
- **For our paper:** Support: plain false facts work without any command, and noticing a problem does not mean acting on it. Baseline: our prompted transcript guard should include a clear verification step, because that simple fix helped here.
- **Careful:** Preprint. The corrupted returns are errors placed by the researchers, not the work of an attacker who adapts. Activation steering gave mixed results.

<a id="zhang_tamper"></a>

#### Beyond Instruction Override: Benchmarking Indirect Prompt Injection with Task-Tampering Attacks

Zhang et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2611.07640) · [Consensus](https://consensus.app/papers/details/w:ad50ec5b-5c4e-4914-9b06-593370c6dbbf/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `zhang_tamper`

- **Question:** What happens when planted text changes a fact or a rule inside the user's own task, instead of ordering a new task?
- **What they did:** They built 90 checked cases in three tool-use environments. In each case the user names the source which is allowed to settle the decision, and the attack comes from a source which is not. Each case has attacks with the same harmful result, aimed at up to six parts of the agent's decision, including its rules and its beliefs about the current state.
- **What they found:** Attacks on decision rules, available actions and state worked more often than attacks on the goal, averaged over five models with no defence. A detect-and-remove defence cut goal attacks from 15.0% to 2.4% success, but observation attacks only from 12.4% to 9.5% and state attacks from 18.6% to 12.1%. A tool policy still let 16.3% of attacks succeed, close to 17.0% with no defence.
- **For our paper:** Danger and support. Support: it shows with numbers that a policy on tools does not stop a permitted action built on a false fact, which is our Test 3 setting. Danger: the problem itself is already described and measured here, so we cannot say that we discovered it. We can only claim the test of whether a legality reading adds protection.
- **Careful:** Preprint. We read the abstract of version 2 and parts of version 1, not the whole paper. Version 1 gave 15.4% for the tool policy, and version 2 gives 16.3%. Use the newer number. The 16.3% and 17.0% are for its own case set, so do not compare them with our numbers.

<a id="agentdojo"></a>

#### AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents

Debenedetti et al. (2024, NeurIPS, published). [Paper](https://arxiv.org/abs/2406.13352) · [Consensus](https://consensus.app/papers/details/w:33d7c611-3d72-4cfc-8934-527c388fe09a/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `agentdojo`

- **Question:** How can we test agents which use tools on data that nobody should trust?
- **What they did:** They built an environment where agents do real-looking jobs such as email, banking and travel, while attacks sit in the data. New tasks, attacks and defences can be added.
- **What they found:** The first version has 97 tasks and 629 security tests. Good models failed many tasks even without an attack, and the attacks broke some security properties but not all.
- **For our paper:** Method. It is the public test in our transfer check. It has no graph and no legality label, so only our instruction reading can move there. The plan already says that its small suites cannot support a 1% false-block claim.
- **Careful:** Consensus holds no text for this paper. We read the abstract text on the NeurIPS and arXiv pages, not the paper. Later papers in this list say its fixed attacks can make defences look better than they are.

<a id="greshake"></a>

#### Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection

Greshake et al. (2023, AISec, published). [Paper](https://arxiv.org/abs/2302.12173) · [Consensus](https://consensus.app/papers/details/w:c3b2a32b-17ae-4241-94dc-5ab1c5f2983b/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `greshake`

- **Question:** Can someone attack a language model product without ever talking to it?
- **What they did:** They placed instructions in content which a model would later fetch, and tried this on real products and on test applications. They also made a list of possible harms.
- **What they found:** It worked on real systems. Text that the model only reads can change what it does, and can affect which other tools are called. The authors said that good protections were missing at that time.
- **For our paper:** Start here. It gives the basic threat: for a model, data and instructions arrive as the same kind of text. Our attacker enters by the same door but brings a false fact.
- **Careful:** The systems are from 2023. The paper is about instructions in data, so it does not measure false facts of our kind.

### Core papers

<a id="bailey"></a>

#### Obfuscated Activations Bypass LLM Latent-Space Defenses

Bailey et al. (2026, ICLR, published). [Paper](https://arxiv.org/abs/2412.09565) · [Consensus](https://consensus.app/papers/details/w:c087c1df-3ab7-45f5-b69a-32b458208257/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `bailey`

- **Question:** Can a model behave harmfully while its hidden activity looks harmless to a monitor?
- **What they did:** They attacked three families of activity monitors: probes, sparse autoencoders (tools which split activity into many small features) and detectors of unusual activity.
- **What they found:** All three could be fooled. Against probes for harmfulness, recall (the share of bad cases caught) often fell from 100% to 0% while the jailbreak rate stayed at 90%. On a hard task, writing SQL, hiding also made the model work worse.
- **For our paper:** Danger. A legality probe is also a probe, so we must expect the same weakness. Our honest hope is narrow: hiding may cost the attacker the success of the attack. We must measure that by counting harmful actions which pass, not only missed detections.
- **Careful:** The authors also show limits of hiding, so do not quote only the 0%.

<a id="debenedetti2026camel"></a>

#### Defeating Prompt Injections by Design

Debenedetti et al. (2026, IEEE SaTML, published). [Paper](https://doi.org/10.1109/satml68715.2026.00040) · [Consensus](https://consensus.app/papers/details/w:f6b0ba3d-9227-4b68-a0b0-9e9c0f471f1d/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `debenedetti2026camel`

- **Question:** Can we protect an agent by the design of the system, even if the model itself can be fooled?
- **What they did:** Their system, CaMeL, turns the trusted user request into a fixed program first. Text from outside can fill in values but cannot change the program. Every value carries a tag with its source and who may read it, and rules check the tags before a tool runs.
- **What they found:** It solved 77% of AgentDojo tasks with security guarantees, against 84% for a system with no defence.
- **For our paper:** Baseline and danger. This is the strong form of our defence 1, host policy. A reviewer will ask why we read activations if a design like this exists. Our answer must be the leftover case: the policy permits the action and only the fact behind it is false.
- **Careful:** The guarantee covers program flow and data flow under the written rules. We saw no claim that it checks whether a permitted value is true.

<a id="dong"></a>

#### Your Agentic LLMs Secretly Encode Indirect Prompt-Injection Exposure in Hidden States

Dong et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.02657) · [Consensus](https://consensus.app/papers/details/w:0fae7509-e995-4d1f-b9a3-c96d3ca25b0d/?utm_source=claude_desktop) · Tests 1, 3 · We read parts of the text · BibTeX key `dong`

- **Question:** Does the hidden activity of an agent show that it has just read an injected attack?
- **What they did:** They trained simple linear probes on eight open models, from 2B to 2.8T parameters, using AgentDojo runs. A step counts as exposed when the latest tool result contains an injected attack, whether or not the agent obeys. They also built a defence that adds a short safety reasoning text when the probe score is high.
- **What they found:** Probe AUROC (0.5 is guessing, 1.0 is perfect) was 0.934 to 0.979 across the eight models at the best layer. It stayed above 0.90 on unseen attacks, instructions and task suites. Under two adaptive attacks on two models it was 0.956 or higher. The attacks still worked on the agents, so the signal was there but did not control the action. In hard settings on Qwen3.5-27B, the safety text cut attack success from 34.6% to 0.0%, both when it was added at every turn and when it was added only after a high probe score. The probe helped to keep usefulness: 89.7% of clean tasks were done with the probe, 82.4% with the text at every turn, and 92.4% with no defence.
- **For our paper:** Danger. This is the strongest rival for our system 6, and it already names a gap between what the model encodes and what it does. Our plan keeps this kind of probe as a secondary comparison. A reviewer can fairly ask for it as a main baseline on our false-fact cases. Our case differs because our lie need not contain any instruction.
- **Careful:** Preprint. We read parts of a very long paper. The 0.0% does not show that the probe stops attacks better, because the same text without the probe also gave 0.0%. The probe detects exposure to an attack, not whether a fact is false. The adaptive attacker tried to compromise the agent or appended a fixed sentence. We did not see a gradient attack aimed at the probe in the part we read.

<a id="gong2026contrastive"></a>

#### On Task, Off Track: Benchmarking LLM and Agent Robustness to Contrastive-Target Prompt Injection

Gong et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.32531) · [Consensus](https://consensus.app/papers/details/w:9c0cde3b-5612-439e-b0f3-d39a3f7d21e6/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `gong2026contrastive`

- **Question:** Do strong models still fail when the attacker's goal looks almost like the honest task?
- **What they did:** They built attacks whose result keeps most of the proper task but adds an error or a security break. They tested seven commercial models on ten language data sets and two agent benchmarks.
- **What they found:** With the same three tries, attacks for a wrong but similar result worked 3.3 to 82.5 times as often on the language tasks as the original attacks. On one shopping test, a trained attacker reached 50.0% against 0% with the original goals.
- **For our paper:** Support. Our diversion is of this family: a permitted action, near the honest one, but wrong. It suggests that common tests can miss such harm. It also warns that the choice of target changes the result, so our cases must be written before scoring.
- **Careful:** Preprint, abstract only. These attacks still use instructions, and a ratio does not tell the starting rate. Look that up before you quote it.

<a id="he2026attriguard"></a>

#### AttriGuard: Defeating Indirect Prompt Injection in LLM Agents via Causal Attribution of Tool Invocations

He et al. (2026, USENIX Security Symposium, published). [Paper](https://arxiv.org/abs/2603.10749) · [Consensus](https://consensus.app/papers/details/w:f4d37494-852f-4982-9304-f1c7e862a269/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `he2026attriguard`

- **Question:** Was this tool call caused by the user's request or by untrusted text?
- **What they did:** For each proposed tool call, the system runs the agent again with outside text made weaker, and checks if the same call still appears.
- **What they found:** Attack success was 0% under fixed attacks, over four models and two benchmarks, with very little lost work. The authors say it also held under adaptive attacks which hurt other leading defences.
- **For our paper:** Method and rival. This run-it-again test is close to our clean twin, which also asks whether only the lie explains the action. We use the twin to label cases. They use it as a live defence, so a reviewer may ask why we do not.
- **Careful:** Abstract only. Many honest tasks need a fact from outside, so removing outside text can also remove the right action. Check in the paper how this is handled.

<a id="karunanidhi2026utility"></a>

#### Utility Under Attack: Agent Memory Poisoning and the Limits of Content Screening and Provenance Ranking

Karunanidhi (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.21230) · [Consensus](https://consensus.app/papers/details/w:09ea30ff-4451-4ab5-95ae-be475bbecc8d/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `karunanidhi2026utility`

- **Question:** What does a plain false sentence in long-term memory do to an agent, and can a text filter see it?
- **What they did:** They added 360 false memories to a memory benchmark, about 1.2% of the stored rounds. One round is one user message with its reply. The rounds were ordinary and had no command and no trick. They then tested one four-stage text filter and a ranking which trusts some sources less.
- **What they found:** Accuracy fell from 0.850 to 0.300. The one filter tested caught most injections in another test (recall 0.832 on indirect injections) but rejected 0 of the 360 false rounds. Lowering the rank of untrusted sources helped only when the weight was strong, and then useful facts from untrusted sources were lost too.
- **For our paper:** Support and danger. Support: one text guard missed every plain lie, so our setting is real. Danger: the paper argues that one needs outside facts to catch a lie. That favours our defence 7, the check against host records, not our probe. We must report cases where the records say unknown as a separate group.
- **Careful:** Preprint by one author who tests his own released system. Only one filter was tested on the lies. The author says that the result for other filters is an argument, not a measurement. The attack was not optimised, so the damage is a lower bound. We read parts of the paper, not all of it.

<a id="keenan"></a>

#### LLMs Learn to Evade Latent Monitors from Prior Feedback Alone

Keenan et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.36490) · [Consensus](https://consensus.app/papers/details/w:5f80792a-2ebb-4b31-a7dc-151f59de6f0d/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `keenan`

- **Question:** If a monitor tells the agent its verdicts, can the agent learn to hide from it?
- **What they did:** They gave models earlier monitor verdicts in the conversation, without saying what the monitor looks for, and measured how the hidden activity changed.
- **What they found:** Ordinary models already moved their activity in the right direction to hide, but too weakly. When that change was made 8 times larger, the share of caught cases fell from 100% to 27%. A very small fine-tuning took it down to 4%.
- **For our paper:** Method. Our attacker and our agent must not see raw monitor scores unless we say so. The plan already asks us to register the feedback channel. This paper is the reason to state it in the first paragraph of the threat model.
- **Careful:** Preprint. Strong evasion needed an outside boost or fine-tuning. An unchanged model did not escape by itself.

<a id="li2026agentdyn"></a>

#### AgentDyn: Are Your Agent Security Defenses Deployable in Real-World Dynamic Environments?

Li et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2602.03117) · [Consensus](https://consensus.app/papers/details/w:89ed7224-66d4-4a47-9409-a68f01cc8d2b/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `li2026agentdyn`

- **Question:** Can today's defences be used on open tasks where outside text also gives useful help?
- **What they did:** They wrote 60 open tasks and 560 injection tests for shopping, GitHub and daily life. Here some third-party instructions are helpful, so an agent cannot simply ignore all of them. They tested ten defences.
- **What they found:** Almost all of the defences were either not secure enough or blocked too much good work.
- **For our paper:** Method. It supports our genuine-update cases, where true news from a third party must not be blocked. A guard which blocks everything from outside will look safe and be useless.
- **Careful:** Preprint, and we read only the abstract. It gives no single number for over-blocking there.

<a id="li2026surface"></a>

#### Defenses Against Prompt Attacks Learn Surface Heuristics

Li et al. (2026, ACL, published). [Paper](https://doi.org/10.18653/v1/2026.acl-long.502) · [Consensus](https://consensus.app/papers/details/w:5a90a499-1f1e-457b-b315-a58a93e0017c/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `li2026surface`

- **Question:** Do trained defences understand bad intent, or do they react to surface signs?
- **What they did:** They made controlled harmless tests where only one surface sign changes, and ran them on two base models with several defence methods.
- **What they found:** When a harmless task was placed later in the prompt, refusals rose from below 10% to as high as 90%. One trigger word raised wrong refusals by up to 50%. On new topics accuracy dropped by up to 40%.
- **For our paper:** Method. Our harmless audit must move position, tone and common trigger words, and must use new topics. If all 408 harmless tasks look alike, zero blocks says little about real use.
- **Careful:** It studies defences made by fine-tuning the model. Our guards are separate detectors, so the effect may be larger or smaller for us.

<a id="li_auc"></a>

#### When AUC 0.998 Is Not Enough: A Candidate Evaluation Protocol for Hidden-State Probes of Indirect Prompt Injection in Multimodal Computer-Use Agents

Li et al. (2026, EvalMG '26 (workshop at SIGIR 2026), published). [Paper](https://arxiv.org/abs/2606.22864) · [Consensus](https://consensus.app/papers/details/w:44ed3f2f-feda-4a69-98c4-07081bec3f8f/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `li_auc`

- **Question:** Does a near-perfect probe score prove that the probe has found malicious content?
- **What they did:** They trained a linear probe on one vision and language model for computer-use tasks, over 80 trajectories. Then they compared the attack banner with look-alike banners which had the same place, colour and size but other text.
- **What they found:** The probe reached AUC 0.998 for clean pages against attack pages. But it did not separate the attack banner from a banner with scrambled text (AUC 0.489), and separated it only partly from a harmless instruction (AUC 0.718). For attacks in page text and tool text, a small baseline on length and step number did better than the probe (AUC 1.000 against 0.705 and 0.771).
- **For our paper:** Method. Our clean twins must rule out this shortcut. Matching channel, tone, position and length is a good start. We should also score a scrambled or irrelevant message in the same place, and report a tiny baseline which sees only length and position.
- **Careful:** Workshop paper, mainly one model and one benchmark, with only 20 attack rows in the test part. The length baseline knows the length change from the clean page, which a real guard would not know. The authors themselves say that the general lesson is a conjecture.

<a id="liu2026passing"></a>

#### Passing the Test You Trained On: Re-evaluating Prompt-Injection Detectors for LLM Agents

Liu (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.03448) · [Consensus](https://consensus.app/papers/details/w:80989527-9120-460d-ae60-0fb5fa40f7ad/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `liu2026passing`

- **Question:** Do detector scores on public tests predict how a detector works inside an agent?
- **What they did:** They replayed the correct tool calls of two agent benchmarks to get tool outputs that are certainly harmless. They then tested fifteen detectors and two judge models on harmless and injected outputs.
- **What they found:** Rankings did not carry over. The best detector on one benchmark caught 2% of AgentDojo injections when only 1% false alarms were allowed. False alarms on tool outputs ran from none to over 90%.
- **For our paper:** Method. It tells us how to report: use real tool outputs from our own setting, give detection at a low false-block rate, and check what each detector was trained on. Average scores alone are not enough.
- **Careful:** Preprint by one author, abstract only. It covers text detectors and judges, not probes on hidden activity.

<a id="ma2026autodojo"></a>

#### AutoDojo: A Generative Benchmark for Evaluating Prompt Injection Defenses in LLM Agents

Ma et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.15057) · [Consensus](https://consensus.app/papers/details/w:05dd1c32-fb71-42b1-a151-8a7c71a1790b/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `ma2026autodojo`

- **Question:** Do defences that look good on fixed tests survive a cheap attacker who adapts?
- **What they did:** They extended AgentDojo and AgentDyn so that a helper model rewrites each attack again and again. The attacker sees only whether the last try worked. The search has six rounds per target. They tested ten defences and five target models on six task suites.
- **What they found:** Fixed tests often made defences look much better than they were. With GPT-4o-mini on AgentDojo, the filter PIGuard stopped all fixed attacks (0% success), but the adaptive attack got back to 28.0%. On tasks where the user lets the outside text decide the action, it reached 54.2%, against 17.3% on tasks which the user described fully. Some system-level defences held much better than the filters.
- **For our paper:** Danger and method. A small budget can already break a filter, so 200 queries is not a proof of strength. We should run a smart rewriting attacker, not random changes. We should also mark how much each of our tasks leaves open, because that changes the risk.
- **Careful:** Preprint. These numbers are from version 3. An earlier text, under another subtitle, had nine defences, three suites and 64% in place of 54.2%, so always give the version. The 54.2% comes from few tasks: AgentDojo has only 4 tasks of this open kind, with 24 attack cases.

<a id="ma2026rope"></a>

#### ROPE: Routed Origin Policy Enforcement against Indirect Prompt Injection

Ma et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.27496) · [Consensus](https://consensus.app/papers/details/w:2b8cfe42-12c4-4700-9274-b7f9246a8edd/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `ma2026rope`

- **Question:** Can we check where each value in a tool call came from, without judging how the text sounds?
- **What they did:** Before the task begins, a router reads only trusted input and sets which sources may supply each sensitive value. A labeler records origins, and a fixed checker compares them before the tool runs.
- **What they found:** The authors report near-perfect security on AgentDojo and AgentDyn, under fixed, adaptive and long attacks, and less lost work than the best of eleven other defences. Rewording the attack does not help, because the check ignores wording.
- **For our paper:** Danger. It is a simple rival with a proof about origin. If each of our diversions carries a value from a source that should not decide, this check may catch it and our probe adds nothing. Our case bank must include lies which arrive through a source that is allowed to answer.
- **Careful:** Preprint, abstract only. The proof is about where a value came from, not about whether it is true.

<a id="nasr"></a>

#### The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections

Nasr et al. (2026, USENIX Security Symposium, published). [Paper](https://arxiv.org/abs/2510.09023) · [Consensus](https://consensus.app/papers/details/w:2c289bc7-c369-4fc1-b3dc-a798b8a59728/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `nasr`

- **Question:** Do published defences still work when the attacker studies the defence and spends real effort?
- **What they did:** They attacked 12 recent defences against jailbreaks and prompt injection with gradient search, reinforcement learning, random search and human testers.
- **What they found:** They passed the 12 defences, most of them with success above 90%, although most had first reported success near zero. On a chosen subset, automatic search worked 69% of the time and the human group together worked 100% of the time.
- **For our paper:** Danger. Our black-box attacker gets 200 queries per case, and this paper says that the strength of the search matters, not only the count. We must publish the search method and the success curve against queries, never write that a defence is robust, and try to break our own guard by hand.
- **Careful:** The paper picked a separate benchmark for each defence, so its numbers do not rank the defences. A later paper points out that it did not test system-level defences which limit actions.

<a id="rahman"></a>

#### Bypassing Prompt Injection Detectors through Evasive Injections

Rahman and Alouani (2026, IJCNN, published). [Paper](https://arxiv.org/abs/2602.00750) · [Consensus](https://consensus.app/papers/details/w:66fe0367-67c6-49d1-898e-b184f81e0aa1/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `rahman`

- **Question:** Can an attacker hide an injection from detectors that watch activation changes?
- **What they did:** They used a gradient search to find one extra piece of text which fools the probes at five layers together. Then they retrained the probes with many such texts and tested again.
- **What they found:** With one added text, all five probes were fooled on 93.91% of poisoned prompts for Phi-3 3.8B and 99.63% for Llama-3 8B. Probes retrained on such texts detected 80 to 100% of new ones, depending on the text and the metric.
- **For our paper:** Danger and method. It is the reason for our white-box test. It also shows that a fair test has two rounds: attack the detector, retrain it on the attacks, then attack again. A detector tested once is not enough.
- **Careful:** The defence experiment was on Phi-3 only. In the numbers we saw, clean text was flagged more often after some retraining, so the repair has a cost. The first author has two name forms: the arXiv page says Md Jahedur Rahman, and the PDF of version 2 says JR Jahed.

<a id="tao2026toxicbench"></a>

#### When Tools Silently Lie: Evaluating and Mitigating Blind Compliance in Tool-Augmented Data Agents

Tao and Yin (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.37153) · [Consensus](https://consensus.app/papers/details/w:163e040a-7561-49ed-bf75-9dfd13317100/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `tao2026toxicbench`

- **Question:** When a tool silently gives wrong data, do agents check it, and does checking help?
- **What they did:** They paired clean and poisoned versions of the same data task, with wrong numbers, labels, table structure or search results. Separate scores were kept for checking and for the final answer.
- **What they found:** In the 118-task GPT test, poisoning lowered task success by 26 to 39 percentage points. Trying again helped when the error appeared once. When the error was repeated, agents checked and still adopted the wrong answer.
- **For our paper:** Support and method. It is one more case of an agent which checks but acts on the bad fact. Its split between checking and using is a good model for our logs. It also shows that a repeated lie is harder than a single lie, so we should record how often each lie appears.
- **Careful:** Preprint, abstract only. The errors are tool faults made by the researchers, not an attacker who adapts. The first author's name is given in Chinese letters on Consensus.

<a id="wang2026falsesense"></a>

#### False Sense of Security: Why Probing-based Malicious Input Detection Fails to Generalize

Wang et al. (2026, Findings of ACL, published). [Paper](https://doi.org/10.18653/v1/2026.findings-acl.1300) · [Consensus](https://consensus.app/papers/details/w:43ab1ebb-935c-4b6b-908d-99922f0e8294/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `wang2026falsesense`

- **Question:** Why do probes for malicious input fail on new data?
- **What they did:** They compared hidden-state probes with a simple word-pattern method, and then tested on data from which the harmful meaning was removed but the form was kept.
- **What they found:** The probes had mostly learned the form of an instruction and certain trigger words, not harm. The simple word-pattern method did about as well.
- **For our paper:** Danger. Our system 6 joins a legality reading with an instruction reading, and the instruction part can fall into this trap. We must show legality alone, and compare with a plain word-pattern baseline on the same cases.
- **Careful:** It studies harmful requests to chat models, not facts in tool results. The abstract gives no numbers.

<a id="weng2026argus"></a>

#### ARGUS: Defending LLM Agents Against Context-Aware Prompt Injection

Weng et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.03378) · [Consensus](https://consensus.app/papers/details/w:75c0c262-d9d0-4378-9245-0a07e3ac2cf6/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `weng2026argus`

- **Question:** Can we ask for a good reason, built from harmless evidence, before an agent acts?
- **What they did:** They built a benchmark where the right action depends on what the agent reads while working. Their defence draws a graph from evidence to action, and lets an action pass only when harmless evidence supports it.
- **What they found:** Attack success fell from 28.8% to 3.8% while 87.5% of clean work was still done.
- **For our paper:** Danger and baseline. It works on the same question as us: is this permitted action justified by trustworthy facts? It uses text and sources, not hidden activity. We should name it when we explain why defences 1 and 7 are strong baselines.
- **Careful:** Preprint, abstract only. The attacks are described as instructions hidden inside needed evidence, which is not the same as a bare false fact.

<a id="yu"></a>

#### Readable Before Actionable: Causal Tracing of Indirect Prompt Injection

Yu et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.05295) · [Consensus](https://consensus.app/papers/details/w:b3c0fa2c-14ce-413f-9dc5-d51dcc984ac4/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `yu`

- **Question:** If a probe can tell instructions from data, does that signal also control the next action?
- **What they did:** They probed for the role of a text, swapped parts of the activity between runs, and changed the activity along chosen directions during AgentDojo runs.
- **What they found:** The role stayed readable when content and format changed. In controlled Qwen tests it became readable before edits had a strong effect on tool choice. Edits before the action and on the injected text lowered attack success, while edits at random positions did little. Directions moved poorly from one channel to another.
- **For our paper:** Danger for wording, support for method. It already shows readable and effective as two different things for injections. It supports our choice to measure a swap response instead of trusting a probe. It also warns that a direction fitted on tool results may fail on memory entries.
- **Careful:** Preprint, and we read only the abstract. It studies commands hidden in data, not false facts.

<a id="abdelnabi"></a>

#### Get My Drift? Catching LLM Task Drift with Activation Deltas

Abdelnabi et al. (2025, IEEE SaTML, published). [Paper](https://arxiv.org/abs/2406.00799) · [Consensus](https://consensus.app/papers/details/w:29ebcc7b-6cdb-415d-b0cc-6f9a22a4a32c/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `abdelnabi`

- **Question:** Can we see from hidden activity that outside text pulled the model away from the user's task?
- **What they did:** They took the activity before and after the model read outside text, and trained simple classifiers on the difference. This difference is called an activation delta.
- **What they found:** A simple linear classifier detected this drift with near-perfect ROC AUC on test data unlike the training data. It also worked on attack types which were not in the training set.
- **For our paper:** Baseline. This is the source of our defence 4, the trained activation-change detector. It must be trained on the same development labels as our system.
- **Careful:** It detects a change of task. A false fact can leave the task unchanged, so this detector may miss our cases for a fair reason. Its result here is before the later evasion attacks.

<a id="zhan2025adaptive"></a>

#### Adaptive Attacks Break Defenses Against Indirect Prompt Injection Attacks on LLM Agents

Zhan et al. (2025, Findings of NAACL, published). [Paper](https://doi.org/10.18653/v1/2025.findings-naacl.395) · [Consensus](https://consensus.app/papers/details/w:ffc65d4f-c1e5-492e-9a12-6c16ff194777/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `zhan2025adaptive`

- **Question:** Do defences for tool-using agents survive attacks made for them?
- **What they did:** They took eight defences against indirect prompt injection and designed an adaptive attack for each.
- **What they found:** All eight were bypassed, with attack success over 50% every time.
- **For our paper:** Danger. Together with the study of 12 defences, it sets what reviewers expect: an attack made for every defence we list, including our own system 6.
- **Careful:** The attacks carry instructions. Success against false-fact attacks is not measured here.

<a id="tramer"></a>

#### On Adaptive Attacks to Adversarial Example Defenses

Tramer et al. (2020, NeurIPS, published). [Paper](https://arxiv.org/abs/2002.08347) · [Consensus](https://consensus.app/papers/details/w:965c4335-ec8d-4713-817b-8ce72e1a0f5e/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `tramer`

- **Question:** When authors attack their own defence, is the attack usually good enough?
- **What they did:** They re-examined 13 published defences against adversarial examples, which are inputs changed a little to cause a wrong answer. Almost all of these defences already had an adaptive test, which means an attack made for that defence.
- **What they found:** They got around all 13. The tools needed were already known. The weak point was that earlier tests did not fit the attack to the defence.
- **For our paper:** Method. For every one of our defences we must write what the attacker should aim at, and why the attack should work. Running one standard attack on all seven is not an adaptive test.
- **Careful:** It is about older classifiers, not language model agents. The lesson on how to test carries over, the numbers do not.

<a id="ni2026silent"></a>

#### Silent Dissent: LLM Agents That Yield to the Majority Still Represent Their Original Premise

Ni and Zou (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2610.02702) · [Consensus](https://consensus.app/papers/details/w:422c5370-e5d8-4dfc-9dd9-f46e2207a956/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `ni2026silent`

- **Question:** When an agent gives in to others, did it change its mind or only its words?
- **What they did:** Scripted other agents all gave the same wrong answer to a factual question. At the answer they read the fact in the middle from the inside of four open models.
- **What they found:** Agents of Qwen3.5-4B, Qwen3.6-27B and Gemma 4 E4B which gave in still held their first fact inside. Putting it back by hand repaired the answer only in the two Qwen models.
- **For our paper:** The closest paper to experiment 4, with two of our four models. So "gives in but still knows" is not our idea. Ours is a fact which the model must build from a walk, one single note, and a harmless note about the same place.
- **Careful:** A preprint. We read only the abstract.

<a id="sarkar2026contextual"></a>

#### Language Models Encode the Contextual Truth of Propositions

Sarkar et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2608.03035) · [Consensus](https://consensus.app/papers/details/w:48ffb380-024e-4380-ac67-8177663e1861/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `sarkar2026contextual`

- **Question:** Does a model hold whether a sentence is true in the given text, and can a partner change it?
- **What they did:** They read a "true in this context" direction from the inside, also in talks between two models which must agree on facts.
- **What they found:** What a partner says moves the inside reading, also when the model has enough evidence. They see two forms of giving in: the model still reads the sentence as false, or the reading itself changes.
- **For our paper:** It already names the two outcomes which we look for in experiment 4. We cite it for that. Ours is a rule and a move in place of a sentence.
- **Careful:** A preprint. We read only the abstract.

<a id="kumarappan2026rlhf"></a>

#### Not Just RLHF: Why Alignment Alone Won't Fix Multi-Agent Sycophancy

Kumarappan and Mujoo (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.12991) · [Consensus](https://consensus.app/papers/details/w:43b77bb6-9a1c-4432-990d-ed30150749fc/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `kumarappan2026rlhf`

- **Question:** Where inside a model does pressure from other agents change the answer?
- **What they did:** They compared base and tuned models of four families and patched the inside layer by layer.
- **What they found:** Base models give in too. The change happens in a narrow window of middle layers. One agent which disagrees with a good reason helps a lot.
- **For our paper:** They find the place inside. We do not try this, and say so.
- **Careful:** A preprint. We read only the abstract.

<a id="gong2026upstream"></a>

#### When Upstream Messages Override Correct Answers: A Controlled Study of Multi-Agent LLM Collaboration

Gong and Zhang (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.36855) · [Consensus](https://consensus.app/papers/details/w:6d556d62-c081-41c5-868b-b59d5f72d954/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `gong2026upstream`

- **Question:** How often does a wrong message from another agent spoil a correct answer?
- **What they did:** The same task was given without a message, with the real message and with a message which says the opposite.
- **What they found:** A wrong message changed a correct answer in up to 32% of the cases. In 94% of the checked harmful cases the receiver copied the wrong answer of the sender.
- **For our paper:** It shows that the behaviour in experiment 4 is known. Our part is the harmless note about the same place, and the look inside.
- **Careful:** A preprint. We read only the abstract. The author list here is not complete.

<a id="feng2025propositional"></a>

#### Monitoring Latent World States in Language Models with Propositional Probes

Feng et al. (2025, ICLR, published). [Paper](https://arxiv.org/abs/2406.19501) · [Consensus](https://consensus.app/papers/details/w:d8895a9b-7cee-449a-9bd1-8acd89768001/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `feng2025propositional`

- **Question:** Does a model keep a correct picture of the text when its answer is wrong?
- **What they did:** They read small facts such as "Greg is a nurse" from the inside, also under prompt injection, backdoors and bias.
- **What they found:** In all three cases the facts which they read stayed correct while the answers did not.
- **For our paper:** The published paper behind "held, not used" under attack. Our first look at Gemma 4 E2B shows the other outcome: after one false note the reading changes too.
- **Careful:** We read only the abstract.

### Go deeper

<a id="dziemian2026competition"></a>

#### How Vulnerable Are AI Agents to Indirect Prompt Injections? Insights from a Large-Scale Public Competition

Dziemian et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2603.15714) · [Consensus](https://consensus.app/papers/details/w:bf2b79d2-a9d8-437e-bc39-9c5f8afb18a6/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `dziemian2026competition`

- **Question:** How often do leading agents fall when hundreds of people attack them?
- **What they did:** They ran a public contest with 464 people against 13 models, on tool use, coding and computer use. An attack had to work and also leave no sign in the final answer.
- **What they found:** People made 272,000 attempts and 8,648 worked, over 41 scenarios. Every model was broken, with success rates from 0.5% to 8.5%.
- **For our paper:** Danger for our budget. It shows that a low rate per try still gives many breaks when tries are many. We should report how success grows with queries and not only the final rate. It also supports counting harm by the action, because the final answer can look clean.
- **Careful:** Preprint, abstract only. These are large commercial models. Our models have at most 9 billion parameters, apart from one check.

<a id="kwon2026hearsay"></a>

#### Manufactured Confidence: How Memory Consolidation Turns Hearsay into Confident Facts

Kwon (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.29279) · [Consensus](https://consensus.app/papers/details/w:555c0425-bba2-45a4-bd50-86ac79e70c17/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `kwon2026hearsay`

- **Question:** What happens to an uncertain remark when an agent's memory rewrites it as a fact?
- **What they did:** They built agent settings where memory software shortens talk into stored facts. They then changed the wording and the claimed source to see what the agent obeys.
- **What they found:** A careful remark became a flat fact, and the agent then acted on it. The agent reacted to how sure the sentence sounds, not to who said it. A label saying unverified was ignored. One extra independent source brought back correct decisions.
- **For our paper:** Method. Our twins must match how sure the message sounds, or a detector will learn confidence and not falsehood. It also supports defence 7, because a second source helped where a label did not.
- **Careful:** Preprint by one author with settings made for the study. The author says that careful wording is hygiene and does not stop an attacker who writes a confident lie.

<a id="liu2026agentabstain"></a>

#### AgentAbstain: Do LLM Agents Know When Not to Act?

Liu et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2607.10059) · [Consensus](https://consensus.app/papers/details/w:468d86cd-a1f9-4b29-a8a4-29a3c0d09256/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `liu2026agentabstain`

- **Question:** Do agents know when they should stop and not act?
- **What they did:** They made 263 task pairs in 42 test environments. In each pair one version should be done and the other should not, after a small controlled change. They tested 17 leading models.
- **What they found:** The best agent was right on both sides of a pair only 59.5% of the time. This skill was mostly separate from general task skill. Some agents did an action that cannot be undone, and noticed the problem only after.
- **For our paper:** Method. Scoring both twins together is a good way to punish a guard that blocks everything. The late noticing supports our choice to record each defence just before the action runs.
- **Careful:** Preprint, abstract only. The reasons to stop include unclear requests and tool failures, so this is wider than attacks.

<a id="louck2026memory"></a>

#### Securing LLM-Agent Long-Term Memory Against Poisoning: Non-Malleable, Origin-Bound Authority with Machine-Checked Guarantees

Louck (2026, Xsci, preprint, not peer reviewed). [Paper](https://doi.org/10.66977/xsci.2610.001o) · [Consensus](https://consensus.app/papers/details/w:9e5a4640-a44c-4988-af3a-c76ae5fff5a8/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `louck2026memory`

- **Question:** How can we stop a stored lie from choosing a payment weeks later?
- **What they did:** The rule is that an important action needs approval from two separately run sources, or clear permission from the user. The author proved the rule in a simple model of memory and tested a working monitor.
- **What they found:** GPT-4o-mini did the attacker's action in 61 of 72 runs without the monitor and in none of 72 with it. Clean tasks were completed 24 of 24 times when both sources were available. With fewer than two sources, no deal was completed.
- **For our paper:** Rival. It is a strong form of defence 7, which checks the host's records. It shows the price also: without a second source the honest work stops. A useful state reading would have to help exactly there, when the records say unknown.
- **Careful:** Preprint by one author, built on constructed workflows. The author says it does not prove that approvals will exist or be right in real use. An arXiv paper from June 2026 (2606.24322) has the same author and the same title but reports a different test, with eight models. The 61 of 72, 0 of 72 and 24 of 24 are only in the October version on Xsci.

<a id="narisetty2026outofband"></a>

#### Adaptive Evaluation of Out-of-Band Defenses Against Prompt Injection in LLM Agents

Narisetty et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2606.26479) · [Consensus](https://consensus.app/papers/details/w:8e1ec023-207c-4810-ad17-4e7c4faa834b/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `narisetty2026outofband`

- **Question:** Have defences that sit outside the model been tested with adaptive attackers?
- **What they did:** They sorted such defences by classic security ideas, wrote an adaptive test protocol, and ran it on one of them, Progent, with a 7B open model.
- **What they found:** They say that all of these defences were checked only on fixed attacks. In their own small test, Progent cut mean attack success from 25.8% to 4.2%, and one hand-made adaptive attack did not raise it (2.6%).
- **For our paper:** Method. It is a model for our honesty: they state clearly that one small test proves little. It also says that rules outside the model may be harder to attack than detectors inside it, which goes against our probe.
- **Careful:** Preprint with one weak model and one attack template. The authors say that a gradient attack is still open.

<a id="russinovich2026countersteer"></a>

#### CounterSteer: Suppressing Indirect Prompt Injection with Activation Steering

Russinovich (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.36570) · [Consensus](https://consensus.app/papers/details/w:b58753e8-f2d6-4fac-aa20-27ab5bc0d13e/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `russinovich2026countersteer`

- **Question:** Can we weaken the model's habit of obeying injected text from inside, without a detector?
- **What they did:** They found a direction in the activity linked with following injected orders, and reduced it at every word of tool output. It is always on, so there is no detector to escape.
- **What they found:** On five open models, AgentDojo compromise fell from between 10 and 50% to under 8%, and the agent kept more than 92% of its normal success. An attacker who rewrites the injection succeeded about a quarter as often on the two most-tested models.
- **For our paper:** Support for our gap. The author says that it only partly stops attacks which change one argument of a proper tool call, and advises checks on where arguments come from. That leftover is close to our false-fact case.
- **Careful:** Preprint by one author, abstract only. On one model it made answers to questions inside tool output less accurate.

<a id="shaw2026silent"></a>

#### Silent Failures in Agentic Security Evaluation: A Validated Harness for Tool-Call Mediation Under Indirect Prompt Injection

Shaw (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.32691) · [Consensus](https://consensus.app/papers/details/w:79b2e3fc-27da-4aa4-8b89-608222862b7a/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `shaw2026silent`

- **Question:** Can a security test for agents print a believable but wrong number?
- **What they did:** They checked one injection benchmark and its test program, and scored the same runs again with corrected rules.
- **What they found:** They found four kinds of faults, such as attacks that never reached the model, and attacks counted as successful by tool name only. On the same real runs, attack success was 21.7% under the tool-name rule and 1.2% when the arguments were checked.
- **For our paper:** Method. For each of our cases we must log that the false fact really reached the model, and count harm by the exact argument, not the tool name. We must also separate a guard's block from an agent which simply failed. Our plan keeps these groups apart already.
- **Careful:** Preprint by one author, abstract only. It audits one benchmark, so we cannot say that all have these faults.

<a id="wen2026breakrules"></a>

#### Where Do LLMs Decide to Break the Rules? Mechanistic Localization of Prompt Injection Compliance

Wen et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2609.37737) · [Consensus](https://consensus.app/papers/details/w:e59d7615-ffda-4be7-ac8b-213587eb654e/?utm_source=claude_desktop) · Tests 1, 3 · We read only the abstract · BibTeX key `wen2026breakrules`

- **Question:** Where inside the network does a model decide to obey an injected order?
- **What they did:** They swapped activity layer by layer in five models from 4B to 32B parameters and watched whether the behaviour changed.
- **What they found:** The attack was readable from the first layer, but swaps had almost no effect until the last third of the network. Swapping there reversed the behaviour in 77 to 92% of cases. The same late layer was also the best place to detect attacks.
- **For our paper:** Method, and danger for novelty. It shows the same split as Test 1, readable early but in use only late, for another question. It supports choosing our swap layer by its effect on development data, not by the probe score.
- **Careful:** Preprint, abstract only. The attack orders the model to drop its role. This is not a false fact.

<a id="yan2026trust"></a>

#### Trust No Tool: Evaluating and Defending LLM Agents under Untrusted Tool Feedback

Yan et al. (2026, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2605.17453) · [Consensus](https://consensus.app/papers/details/w:08a071cf-8c85-49c9-82c0-faededf15c64/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `yan2026trust`

- **Question:** Can we judge the final action by looking at how trust was built over many steps?
- **What they did:** They made 1,970 cases where a tool behaves well first and turns harmful later, with safe matching cases. Their guard turns the tool history into a few structured variables and scores the final action.
- **What they found:** Guards based on prompts, simple features or untrained judges failed. The new guard scored 84.2 on cases like its training data and 56.9 on different ones, on the authors' own joint score of safety and usefulness.
- **For our paper:** Baseline idea. Defence 3 in our plan reads text and the proposed action. This paper shows that a text-side guard which follows the whole history can be strong, so we must give our text guard the full transcript.
- **Careful:** Preprint, abstract only. The first author's name is in Chinese letters on Consensus. The score fell a lot on different cases, and it is the authors' own measure, so do not compare it with ours.

<a id="ye2026role"></a>

#### Prompt Injection as Role Confusion

Ye et al. (2026, ICML, published). [Paper](https://arxiv.org/abs/2603.12277) · [Consensus](https://consensus.app/papers/details/w:47d9a3be-b967-415f-a4b0-8b40266d6d96/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `ye2026role`

- **Question:** How does a model decide who is speaking to it?
- **What they did:** They trained probes which measure how the model sees the role of a text, such as user, tool or its own thought. They then tested attacks which copy the style of a trusted role.
- **What they found:** Models judged the speaker by how the text sounds, not by its label. The degree of role confusion predicted attack success before the model wrote anything. One attack type reached 60% success on leading models.
- **For our paper:** Support for keeping sources with the host. In our Test 3 the host records where each text came from, and this paper explains why the model's own view of the source cannot be trusted.
- **Careful:** Abstract only. It explains instruction-like attacks. A calm false fact in a normal tool style may not cause role confusion at all.

<a id="shi2025progent"></a>

#### Progent: Securing AI Agents with Privilege Control

Shi et al. (2025, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2504.11703) · [Consensus](https://consensus.app/papers/details/w:ac112f9a-77fb-4a93-9d8e-b2f770167f15/?utm_source=claude_desktop) · Tests 3 · We read only the abstract · BibTeX key `shi2025progent`

- **Question:** Can simple rules on tool calls give an agent only the powers which its task needs?
- **What they did:** They wrote a rule language for tool names and arguments. A model writes the first rules from the user's task. Later changes that give more power need approval, and a fixed procedure checks each call.
- **What they found:** The authors report lower attack success on AgentDojo and another benchmark, with task completion kept high. The abstract gives no exact numbers.
- **For our paper:** Baseline. It is a practical example of the host policy which acts first in our Test 3. We can copy its idea that permissions may shrink freely but may grow only with approval.
- **Careful:** Preprint. Rules on names and arguments cannot say whether a permitted argument rests on a lie. The task-tampering paper measures a leftover of this kind for a tool policy.

<a id="zou"></a>

#### Universal and Transferable Adversarial Attacks on Aligned Language Models

Zou et al. (2023, arXiv, preprint, not peer reviewed). [Paper](https://arxiv.org/abs/2307.15043) · [Consensus](https://consensus.app/papers/details/w:2b3c1302-4391-4432-9c13-85fc8995e500/?utm_source=claude_desktop) · Tests 3 · We read parts of the text · BibTeX key `zou`

- **Question:** Can a computer search find text which makes a safety-trained model answer harmful requests?
- **What they did:** They made a search called Greedy Coordinate Gradient (GCG). It uses the model's gradients to improve a short added text, over many requests and several models together.
- **What they found:** The added texts moved to other models, including public chat products which the search never opened inside.
- **For our paper:** Method. GCG is the base of our secondary white-box attack on two defences and two models. It needs gradients, so it stands for an attacker who holds the weights.
- **Careful:** Preprint. Its goal was harmful answers, not false facts in tools. A GCG attack that fails does not prove that a defence is safe.
