# What the reading and our own review change in the plan

On 30 December 2026 we compared our notes on 195 papers (most of them read only as abstracts) with our plan. Then we let a strict reviewer attack the plan itself. The main idea still stands: we did not find a paper which does our full combination. But there are weak places, and three of them are serious.

**All changes here are proposals.** Hemu accepts or rejects them in [`DECISIONS.md`](../DECISIONS.md). The plan itself is not changed.

## Three serious points in our own plan

### 1. The probe may read the coming answer, not legality (D-020)

We read and swap at the last token before the move. The name of the next place is probably already forming there. A model which mostly chooses legal moves then gives us a "legality" probe that really reads its own answer. In that case "held" is empty, the swap moves the answer and not the rule, and the first wrong-map check looks positive for the wrong reason.

**Proposal:** compare the probe with a simple baseline made from the model's own next-token scores. Look at the steps where the model prefers an *illegal* move: does the probe still say what is legal? Measure how much the swap directions overlap with the output directions of the two names. If the baseline is as good as the probe, we may not say "held". **Cost:** small, same runs.

### 2. A good guard will probably fail our 1% test (D-021)

The plan sets each guard to at most 1% wrong blocks, and then asks for **zero** blocks in 408 harmless tasks. These two do not fit together:

| True rate of wrong blocks | Zero blocks in 408 tasks | At most 3 blocks in 931 tasks |
| --- | --- | --- |
| 1% | passes 1.7% of the time | 1.7% |
| 0.5% | 13% | 32% |
| 0.25% | 36% | 79% |
| 0.1% | 66% | 98.5% |

Both columns give the same strict promise, "at most 1%".

**Proposal:** tune to a stricter rate, or use more tasks and allow a few blocks. Decide with the power simulation. **Cost:** more harmless tasks to write.

### 3. Guard 6 has no written rule (D-022)

The diverted action is permitted, and it is also a legal move on the true map. So reading "legal" for it gives no alarm. A useful signal can come only from the move which the agent **avoided**, compared with something. The plan does not say with what, above all when the host's records say "unknown".

**Proposal:** write the exact input and rule before any security case is run. **Cost:** thinking time.

## The closest papers

| Paper | What it already did | What is still ours |
| --- | --- | --- |
| [Zhang et al. (2026)](1_held_or_used.md#zhang2026cma) | Robot policies: two pasts with the same present, memory exchanged, at an early and at a late event. The late effect was **not** smaller | Language models. We swap one named piece of information, not the whole memory. We also read it at each choice, at equal lag |
| [Arghal et al. (2026)](1_held_or_used.md#arghal) | Reads the map of an agent in a grid world, and swaps layers between changed worlds | Same map, different history. Early against late |
| [Mehta and Datta (2026)](1_held_or_used.md#mehta2026plans) | Follows how the effect of an earlier plan on hidden activity falls over the next steps | We exchange one piece of content and watch the choice |
| [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026) | Follows a puzzle state inside while the model writes. It becomes hard to read and partly comes back in another form | We measure reading and response at the same choice. If reading falls, their account fits better, and we say so |
| [Dongre et al. (2026)](1_held_or_used.md#dongre2026) | Follows long chats turn by turn, with a swap that showed no detectable effect | Matched pairs with a known correct answer |
| [Sobotka et al. (2026)](1_held_or_used.md#sobotka2026) | A gap between belief and action in games, over rounds | Exact rule state, and swaps from a matched run |
| [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot) | A graph is equally readable with few or many examples, but used more with more examples | They change the number of examples. We follow one walk |
| [Kowalyshyn et al. (2026)](2_maps_and_planning.md#kowalyshyn) | Patches between prompts which end at the same place on a graph | Their graphs differ. In ours only the history differs |
| [Dubovikov et al. (2026)](4_state_and_hybrids.md#dubovikov) | In hybrid models, answers stay readable while their effect shrinks | Along a walk, for legality |
| [Haraguchi et al. (2026)](1_held_or_used.md#haraguchi2026) | Readable, but the lead over the next item becomes thin | We must report the margin (D-013) |
| [Luo et al. (2026)](1_held_or_used.md#luo) and [Okcu et al. (2026)](1_held_or_used.md#okcu) | "Represented but not used" in agents | We never claim the general idea |
| [Sherawat et al. (2026)](5_warning_and_statistics.md#sherawat) and [Ruan et al. (2026)](5_warning_and_statistics.md#ruan) | Hidden states predict that an agent will fail | The first mistake one full move ahead, beyond a strong opponent, on a sealed model family |
| [Zhang et al. (2026)](6_agent_security.md#zhang_tamper) and [Dong et al. (2026)](6_agent_security.md#dong) | False facts as attacks, and probes which see an injection | Only the question if a reading of *legality* adds protection on permitted actions |

**Sentences which we must not write:** "first to show held but not used", "first to follow use over time", "first to swap matched histories".

## Smaller weak places

| No. | Weak place | Who shows it | Proposal | Extra cost |
| --- | --- | --- | --- | --- |
| D-012 | Our plan calls the professor's 0.50 to 0.70 a probe result and does not mention her three interventions | [Our notes on her paper](../learn/2_professors_paper.md) | Correct both in our paper | none |
| D-013 | Accuracy can stay flat while the signal shrinks. In our toy, a weaker signal alone moved the swap effect from 0.97 to 0.67, with perfect reading and unchanged use | [Haraguchi et al. (2026)](1_held_or_used.md#haraguchi2026), [Beckmann et al. (2026)](2_maps_and_planning.md#beckmann), `src/hnu/toy.py` | Report margin, size of the swapped change, and effect per unit of change | none, same data |
| D-014 | The information can move to other directions late in the walk | [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot), [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026) | Fit probe and searched directions also on late practice choices, always | small, must be timed |
| D-015 | A probe's directions may not be the ones which matter | [Fadnavis et al. (2026)](3_probes_and_swaps.md#fadnavis2026angle), [Luo et al. (2026)](1_held_or_used.md#luo), [Brodjian et al. (2026)](1_held_or_used.md#brodjian), [Makelov et al. (2024)](3_probes_and_swaps.md#makelov) | Three swaps side by side, with held-out scoring and a shuffled search | small, must be timed |
| D-016 | Text length grows with the choice number | [Tong et al. (2026)](2_maps_and_planning.md#tong2026shortest), [Du et al. (2025)](4_state_and_hybrids.md#du_length) | Neutral text in two places, on practice maps | small, exploratory |
| D-017 | A late choice may only look back less at the map | [Dongre et al. (2026)](1_held_or_used.md#dongre2026) | Save attention in all main models, and block it on practice maps | small |
| D-018 | If the model believes the lie, our reading can fail | [Karunanidhi (2026)](6_agent_security.md#karunanidhi2026utility) | Split results, with a separate reading | small, exploratory |
| D-023 | The professor already reports a warning signal | [Our notes](../learn/2_professors_paper.md#7-a-warning-before-the-mistake) | Put attention drift into the strong baseline | small |
| D-005 | A warning score can read only "this map is hard" | [EsfandyariDoulabi et al. (2026)](5_warning_and_statistics.md#esfandyari), [Bulut (2026)](5_warning_and_statistics.md#bulut2026path) | Accept D-005 and show the within-graph result in the main text | several walks per map |

Two more warnings, without a proposal:

- **Hidden states can add very little.** In [Li et al. (2026)](5_warning_and_statistics.md#li2026incremental) the gain over a strong opponent was 0.004 and 0.039 AUROC. We ask for 0.05. H2 can fail, and that is an honest result.
- **Our whole-site swap changes the last token only.** In hybrid models, earlier recurrent work also reaches the answer through the attention memory ([Liang and Jha (2026)](4_state_and_hybrids.md#liang_commit)). So "no effect at this site" is all we may say.
