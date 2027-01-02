# What the reviews and the reading changed

> This page is about the plan of 30 December. The plan of 2 January is shorter, see [`CORE_PLAN.md`](../../registration/CORE_PLAN.md). The reasons below are still useful.

On 30 December 2026 our plan was attacked two times: by our own strict reviewer, and by eight reviewers of Codex. We also compared it with our notes on about 200 papers, most of them read only as abstracts. We checked every technical claim by running it. This page tells what was wrong and what we changed. The decisions are in [`DECISIONS.md`](../DECISIONS.md), the new rules in [`CORE_PLAN.md`](../../registration/CORE_PLAN.md).

The main idea still stands: we did not find a paper which exchanges legality between two histories on the same map, and compares early with late choices at equal lag. That is a statement about our searches, not a proof.

## What was wrong, and the fix

| What was wrong | How we know | What we do now |
| --- | --- | --- |
| A probe which knows only the roads could pass our "held" test | It gets 95.7% balanced accuracy on a map which we built. In pair ranking it gets 50% | Pair ranking (D-024) |
| The swap could move the choice through something which is not legality | A small example where the probe is perfect and only the shared part reaches the choice | The swap is cut in two, and the difference part is the main number (D-025) |
| The probe may read the coming answer | At the last token the next name may already be forming | Three checks, one of them with secret codes after the walk (D-020) |
| A null check was asked at choice 3, where it cannot exist | Listing all walks of a full map with six places | Null pairs at choices 4 to 6, a sham at choice 3 (D-027) |
| Walks went on after the goal | Our own code gave such pairs | A walk stops at the goal. Maps have at least 8 places (D-026) |
| One ticket had the sign the wrong way round | It said late minus early | Step 04, with a worked number: from 0.30 to 0.10 is +0.20 |
| Ordinary random maps cannot give enough pairs | Only 8% to 20% work with 4 roads per place | About 5 roads per place (D-031) |
| Too many questions for the time and the GPU | 246 GPU-hours for three tests | One core paper, at most 59.8 hours (D-028, D-029) |

## The closest papers

| Paper | What it already did | What is still ours |
| --- | --- | --- |
| [Zhang et al. (2026)](1_held_or_used.md#zhang2026cma) | Robot policies: two pasts with the same present, memory exchanged, at an early and at a late event. The two effects are separate estimates (+0.583 and +0.667), so it is **not** settled if the effect falls with time | Language models. We swap one named piece of information, not the whole memory. We also read it at each choice, at equal lag |
| [Mouseli and Moayedi (2026)](1_held_or_used.md#mouseli2026) | Two histories which differ in one legality fact (a file lock), activity copied between them, reading compared with action | Early against late at equal lag, a small named part swapped, same place on a map |
| [Arghal et al. (2026)](1_held_or_used.md#arghal) | Reads the map of an agent in a grid world, and swaps layers between changed worlds | Same map, different history. Early against late |
| [Mehta and Datta (2026)](1_held_or_used.md#mehta2026plans) | Follows how the difference in hidden activity, with and without an earlier plan, falls over the next steps. Plan content, length and position change together | We exchange one piece of content and watch the choice |
| [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026) | Follows a puzzle state inside while the model writes. It becomes hard to read and partly comes back in another form | We measure reading and response at the same choice. If reading falls, their account fits better, and we say so |
| [Dongre et al. (2026)](1_held_or_used.md#dongre2026) | Follows long chats turn by turn. Probes predict if recall will succeed, and a patch in 30 pairs showed no effect which belongs to the right facts | Matched pairs with a known correct answer |
| [Sobotka et al. (2026)](1_held_or_used.md#sobotka2026) | A gap between belief and action in games, over rounds | Exact rule state, and swaps from a matched run |
| [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot) | A graph is equally readable with few or many examples, but used more with more examples | They change the number of examples. We compare early and later choices on one map |
| [Kowalyshyn et al. (2026)](2_maps_and_planning.md#kowalyshyn) | Patches between prompts which end at the same place on a graph | Their graphs differ. In ours only the history differs |
| [Dubovikov et al. (2026)](4_state_and_hybrids.md#dubovikov) | In two small series of hybrid models, answers stay readable while their effect shrinks as attention layers are added | Along a walk, for legality |
| [Haraguchi et al. (2026)](1_held_or_used.md#haraguchi2026) | Readable, but the lead over the next item becomes thin | We must report the margin (D-013) |
| [Luo et al. (2026)](1_held_or_used.md#luo) and [Okcu et al. (2026)](1_held_or_used.md#okcu) | "Represented but not used" in agents | We never claim the general idea |
| [Sherawat et al. (2026)](5_warning_and_statistics.md#sherawat) and [Ruan et al. (2026)](5_warning_and_statistics.md#ruan) | Hidden states predict that an agent will fail | The first mistake one full move ahead, beyond a strong opponent, on a sealed model family |
| [Zhang et al. (2026)](6_agent_security.md#zhang_tamper) and [Dong et al. (2026)](6_agent_security.md#dong) | False facts as attacks, and probes which see an injection | Only the question if a reading of *legality* adds protection on permitted actions |

**Sentences which we must not write:** "first to show held but not used", "first to follow use over time", "first to swap matched histories".

## Smaller weak places

| No. | Weak place | Who shows it | What we do | Extra cost |
| --- | --- | --- | --- | --- |
| D-013 | Accuracy can stay flat while the signal shrinks. In our toy, a weaker signal alone moved the swap effect from 0.97 to 0.67, with perfect reading and unchanged use | [Haraguchi et al. (2026)](1_held_or_used.md#haraguchi2026), [Beckmann et al. (2026)](2_maps_and_planning.md#beckmann), `src/hnu/toy.py` | Report margin, size of the swapped change, and effect per unit of change | none, same data |
| D-014 | The information can move to other directions late in the walk | [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot), [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026) | Fit the probe also on late practice choices | small, must be timed |
| D-015 | A probe's directions may not be the ones which matter | [Fadnavis et al. (2026)](3_probes_and_swaps.md#fadnavis2026angle), [Luo et al. (2026)](1_held_or_used.md#luo), [Brodjian et al. (2026)](1_held_or_used.md#brodjian), [Makelov et al. (2024)](3_probes_and_swaps.md#makelov) | Probe swap, random directions and whole place side by side | small, must be timed |
| D-016 | Text length grows with the choice number | [Tong et al. (2026)](2_maps_and_planning.md#tong2026shortest), [Du et al. (2025)](4_state_and_hybrids.md#du_length) | Neutral text in two places, on practice maps | small, exploratory |
| D-017 | A late choice may only look back less at the map | [Dongre et al. (2026)](1_held_or_used.md#dongre2026) | Save attention in all main models, and block it on practice maps | small |

Two more warnings:

- **Hidden states can add very little.** In [Li et al. (2026)](5_warning_and_statistics.md#li2026incremental) the gain over a strong opponent was 0.0016 and 0.0040 AUROC on open answers, and 0.0289 and 0.0596 on multiple choice. The 0.0596 fell to 0.0387 when the opponent also saw the full answer text. A later warning test which asks for 0.05 can fail.
- **Our whole-site swap changes the last token only.** In hybrid models, earlier recurrent work also reaches the answer through the attention memory ([Liang and Jha (2026)](4_state_and_hybrids.md#liang_commit)). So "no effect at this site" is all we may say.
