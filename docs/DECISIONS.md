# Decisions

One line for each decision. Status is `accepted`, `proposed` or `rejected`. All `proposed` ones must be settled before the freeze (today that is ticket T-07). After the freeze, a change here is an amendment: give date, reason, and who had seen which results.

| No. | Date | Decision | Why | Status |
| --- | --- | --- | --- | --- |
| D-001 | 9 Dec 2026 | One paper with three tests | Agreed plan | accepted |
| D-002 | 26 Dec 2026 | Hemu leads and runs all GPU jobs. Teeyansh takes statistics, Jeffin takes security | Only Hemu has GPU access | accepted |
| D-003 | 26 Dec 2026 | Freeze moves from 21 December to 2 January | Work starts on 27 December. No sealed map has been opened | proposed |
| D-004 | 26 Dec 2026 | Repo stays private until the ICML decision | Double-blind review | rejected on 30 Dec 2026: Hemu made the repo public |
| D-005 | 26 Dec 2026 | Test 2 also reports a within-graph AUROC and a map-difficulty-only baseline (secondary) | [EsfandyariDoulabi et al.](https://arxiv.org/abs/2610.05572): pooled scores mostly read task difficulty | proposed |
| D-006 | 26 Dec 2026 | Test 3 adds a surface-only classifier, which must fail to separate the twins | [Li, Fan and Zhuang](https://arxiv.org/abs/2606.22864): probes can read the message surface | proposed |
| D-007 | 26 Dec 2026 | Attack success is reported at 10, 25, 50, 100 and 200 tries | [Nasr et al.](https://arxiv.org/abs/2510.09023): small fixed budgets are weak evidence | proposed |
| D-008 | 26 Dec 2026 | Exploratory check for places getting mixed up | [Beckmann et al.](https://arxiv.org/abs/2609.21748): failures although the map is good | proposed |
| D-009 | 26 Dec 2026 | Add an AI disclosure statement and choose a reciprocal reviewer | ICML 2027 rules | proposed |
| D-010 | 26 Dec 2026 | The GPU pilot comes first, on 30 throwaway pilot maps which never enter the 150 or the 900 | Find tool and budget problems early, without touching the real maps | accepted |
| D-011 | 26 Dec 2026 | Hemu reviews his own tickets, with proof for each box | Lead's decision | accepted |
| D-012 | 30 Dec 2026 | Our paper describes the professor's results correctly: map similarity about 0.60, probes 71% to 89%, and three interventions | See E-008 and [our notes](learn/2_professors_paper.md) | proposed |
| D-013 | 30 Dec 2026 | Report at every choice the standardised probe margin, the size of the swapped change, and the logit effect per unit of change. If the margin or the size shrinks, we write "the signal got weaker", not "used less" | Accuracy can stay flat while the signal shrinks. In our toy, a weaker signal alone moved the swap effect from 0.97 to 0.67 while reading stayed perfect | proposed |
| D-014 | 30 Dec 2026 | State on which choices the main probe is trained. Always fit the probe and the searched directions a second time on late practice choices. If the late fit brings the effect back, we write "the code moved" | The information can move to other directions | proposed |
| D-015 | 30 Dec 2026 | Always show three swaps together: probe directions, searched directions (scored on held-out pairs, beside the same search with shuffled targets), whole site. Show the probe swap also as a share of the whole-site swap in both windows | A zero for one kind of swap does not mean "not used", and a fall of the whole site changes the story | proposed |
| D-016 | 30 Dec 2026 | Exploratory, on practice maps: neutral text between map and walk, and neutral text between steps | Separates text length only. Choice number and visited places stay tied, by the rule of the game | proposed |
| D-017 | 30 Dec 2026 | Save attention to the map and to visited places in all attention layers of all main models. On practice maps, also block that attention | Late choices may only look back less | proposed |
| D-018 | 30 Dec 2026 | Exploratory: split Test 3 by "model still holds the true map", measured with a separate reading which is not part of guard 6. Report the count in each group | Splitting by the guard's own reading would be circular | proposed |
| D-019 | 30 Dec 2026 | All GPU work and all team dates are on hold until GPU access is clear. Tickets are redesigned after that | Hemu may have lost GPU access for some time | accepted |
| D-020 | 30 Dec 2026 | **Must settle before any run.** Compare the legality probe with a baseline made from the model's own next-token scores. Report its accuracy where the model prefers an illegal move, and the overlap of the swap directions with the output directions of the two names | At the last token the probe may simply read the coming answer. Then "held" is empty and the swap moves the answer, not legality | proposed |
| D-021 | 30 Dec 2026 | **Must settle before the freeze.** Tune guards to a stricter rate than 1%, or use more harmless tasks and allow a few blocks with the exact bound | A guard at exactly 1% passes "zero blocks in 408" only 1.7% of the time | proposed |
| D-022 | 30 Dec 2026 | **Must settle before the freeze.** Write the exact input and rule of guard 6, also for the case where the records say "unknown" | The diverted action is itself a legal move. So reading "legal" for it gives no alarm. The plan does not say what is compared with what | proposed |
| D-023 | 30 Dec 2026 | Put the professor's attention drift into the strong baseline of Test 2, and cite her warning result | It is the direct forerunner of Test 2 | proposed |

D-005 to D-008 are extra analyses on the same runs. They do not change the three main rules and need little extra GPU time. D-005 needs several walks on the same graph, so H-04 must time it.

The reasons for D-012 to D-023, and the possible costs, are in [what the reading changes](research/what_it_changes.md).
