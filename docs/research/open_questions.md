# Open questions, for ambitious readers

Each question here is bigger than our paper, or next to it. For each one: why it is open, the smallest honest first step, and the trap. "Open" means that we did not find an answer in our search of 30 December 2026. Search again before you start.

If you want to try one, open an issue with the "Question or idea" form. Our own paper comes first until 22 January.

## Q1. Fading or not listening: can one measurement separate them?

- **Why open:** [Pereira and Zuidema (2026)](1_held_or_used.md#pereira2026) sees the state fade. [Okcu et al. (2026)](1_held_or_used.md#okcu) and [Luo et al. (2026)](1_held_or_used.md#luo) see it present but weakly tied to action. The tasks and tools are different.
- **First step, on a CPU:** in our toy, build one walker whose map fades and one who stops listening. Which of our numbers can tell them apart? If none can, that is already a finding for us.
- **Trap:** accuracy can stay flat while the margin shrinks. Look at both.

## Q2. Can legality be read in another direction later, and is that direction used?

- **Why open:** [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot) shows that a graph can move to other directions when the prompt changes. We did not find this followed along a walk.
- **First step:** fit a probe on choice 3 and test it on choice 6, and the other way. No swap is needed for this half. The "used" half needs a late swap with both fits. Needs a real model.
- **Trap:** in a space with thousands of dimensions, almost any two directions look unrelated. An angle alone proves little ([Fadnavis et al. (2026)](3_probes_and_swaps.md#fadnavis2026angle)).

## Q3. When is a swap natural?

- **Why open:** [Liu and Chen (2026)](3_probes_and_swaps.md#liu_wrong) shows that a swap can give the right answer through a wrong path, and that a small distance from normal activity does not catch it.
- **First step:** plant a wrong path in the toy, then try to detect it with the distance only.
- **Trap:** choosing the check after seeing which one gives the nice answer.

## Q4. Where does a visited list live in a hybrid model?

- **Why open:** [Afendulev et al. (2026)](4_state_and_hybrids.md#afendulev) finds exact facts in the attention memory. [Liang and Jha (2026)](4_state_and_hybrids.md#liang_commit) finds that recurrent work reaches it earlier, during reading. Their tasks are recall, not a list which grows with each move.
- **First step:** a small hybrid model, 20 walks, and exchange one memory type at a time. A small rented GPU is enough.
- **Trap:** forgetting one of the memories, so that the old history leaks through ([Shin MinSeok (2026)](4_state_and_hybrids.md#minseok_carriers)).

## Q5. Is there any warning left after difficulty is removed?

- **Why open:** [EsfandyariDoulabi et al. (2026)](5_warning_and_statistics.md#esfandyari) and [Bulut (2026)](5_warning_and_statistics.md#bulut2026path) say almost none, early in a run. [Sherawat et al. (2026)](5_warning_and_statistics.md#sherawat) says yes, after a softer check.
- **First step, on a CPU:** simulate walks where only map difficulty matters. Compare the pooled AUROC with the within-map AUROC. We expect the first to look good and the second to be near 0.5. Check it.
- **Trap:** maps where every walk fails, or none fails, give no information inside the map. Count them.

## Q6. Can a probe tell "I believe it" from "it is true"?

- **Why open:** probes can follow what the model believes ([Lu (2026)](5_warning_and_statistics.md#lu2026selfjudge)). For a planted lie this is the whole question.
- **First step:** write 20 base cases on a CPU. Then, with a real model, read legality before and after the lie. Did the reading change to the lie, or stay with the true map while the action changed?
- **Trap:** the lie also changes the text. Use the clean twin.

## Q7. What can stop a lie when there is no record to check?

- **Why open:** [Karunanidhi (2026)](6_agent_security.md#karunanidhi2026utility) shows one text filter which rejected none of 360 plain lies. Source checks help only if the source should not be trusted ([Ma et al. (2026)](6_agent_security.md#ma2026rope)).
- **First step:** list 20 cases where the source is permitted and the record is missing. What would a careful human do? Often: ask, or choose the action which can be undone.
- **Trap:** a guard which stops all honest work ([Louck (2026)](6_agent_security.md#louck2026memory)).

## Q8. Can training make a model use what it holds?

- **Why open:** the plan keeps this as the follow-up paper (section 13). [Matsutani et al. (2026)](2_maps_and_planning.md#matsutani2026fewshot) suggests that use can be raised even without training, by more examples.
- **First step (needs a real model):** count how first mistakes change with 0, 3 and 10 solved examples in the prompt.
- **Trap:** better walking does not prove more use. Measure the swap also.

## How to choose

Pick the question where **both answers would be interesting** and the first step takes less than one week. Write the two possible result sentences before you start. If one of them is boring, choose another question.
