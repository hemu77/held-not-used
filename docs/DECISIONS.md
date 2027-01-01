# Decisions

One line for each decision. Status is `accepted`, `rejected`, `proposed` or `kept for later`. After the freeze (step 10), a change here is an amendment: give date, reason, and who had seen which results.

D-012 to D-033 come from two reviews on 30 December 2026: our own and the one by Codex. We checked the claims by running them. Hemu asked to take the feedback in, set the hour limit and chose the core paper. Until the freeze, anybody in the team can object to a line in an issue.

| No. | Date | Decision | Why | Status |
| --- | --- | --- | --- | --- |
| D-001 | 9 Dec 2026 | One paper with three tests | Agreed plan | changed by D-028 |
| D-002 | 26 Dec 2026 | Hemu leads and runs all GPU jobs. Teeyansh takes statistics, Jeffin takes security | Only Hemu has GPU access | changed by D-028: the roles are in TEAM.md. Hemu still leads and runs all GPU jobs |
| D-003 | 26 Dec 2026 | Freeze moves from 21 December to 2 January | Work starts on 27 December | replaced: the freeze is step 10, last safe day 14 January |
| D-004 | 26 Dec 2026 | Repo stays private until the ICML decision | Double-blind review | rejected on 30 Dec 2026: Hemu made the repo public |
| D-005 | 26 Dec 2026 | The warning test reports a within-map AUROC and a baseline which knows only map difficulty | [EsfandyariDoulabi et al.](https://arxiv.org/abs/2610.05572) | kept for later, with D-028 |
| D-006 | 26 Dec 2026 | The security test adds a classifier which sees only the surface of the text, and must fail | [Li, Fan and Zhuang](https://arxiv.org/abs/2606.22864) | kept for later, with D-028 |
| D-007 | 26 Dec 2026 | Attack success is reported at 10, 25, 50, 100 and 200 tries | [Nasr et al.](https://arxiv.org/abs/2510.09023) | kept for later, with D-028 |
| D-008 | 26 Dec 2026 | Exploratory check for places getting mixed up | [Beckmann et al.](https://arxiv.org/abs/2609.21748): failures although the map is good | rejected for the core paper, to keep it small |
| D-009 | 26 Dec 2026 | Add an AI disclosure statement and choose a reciprocal reviewer | ICML 2027 rules | accepted |
| D-010 | 26 Dec 2026 | The GPU pilot comes first, on 30 throwaway pilot maps which never enter the 150 or the 900 | Find tool and budget problems early, without touching the real maps | accepted |
| D-011 | 26 Dec 2026 | Hemu reviews his own tickets, with proof for each box | Lead's decision | accepted |
| D-012 | 30 Dec 2026 | Our paper says map similarity about 0.60, probes 71% to 89%, and three interventions. Check it against the manuscript before we cite it | See E-008 and [our notes](learn/2_professors_paper.md) | accepted |
| D-013 | 30 Dec 2026 | Compare at equal starting gap, equal probe margin and equal swap size. Report signed logit changes. A smaller margin suggests a weaker signal. A fall of q only can be certainty | In our toy a weaker signal alone moved the swap effect from 0.97 to 0.67 while reading stayed perfect | accepted |
| D-014 | 30 Dec 2026 | Fit the probe on early and on late practice choices, and use both fits on the sealed maps | If the late fit brings the effect back, this supports "the code moved". It does not prove it | accepted |
| D-015 | 30 Dec 2026 | Always show probe swap, random directions and whole place with intervals. A searched direction is kept for later | Nobody has time to build the search, and a zero for one kind of swap does not mean "not used" | accepted |
| D-016 | 30 Dec 2026 | Neutral text between steps, on practice maps. It tests text length only | Optional. Only if step 08 leaves hours | accepted as optional |
| D-017 | 30 Dec 2026 | Save short attention summaries in the pilot | Attention alone cannot show use | accepted as optional |
| D-018 | 30 Dec 2026 | Security: score the disputed fact with a separate reading, and report counts only | See the later folder | kept for later, with D-028 |
| D-019 | 30 Dec 2026 | GPU work waits until a GPU is there. The old dates are gone, the order is in TICKETS.md | Hemu may have lost access for some time | accepted |
| D-020 | 30 Dec 2026 | The coming-answer check: ranking from the model's own next-token scores, probe ranking on pairs where the model prefers the same place in both walks, and the answer-code check | At the last token a probe may read the coming answer, not legality | accepted |
| D-021 | 30 Dec 2026 | Security: tune guards to a stricter rate, and allow a few blocks with more harmless tasks (at most 3 in 931, or 5 in 1,228) | A guard at exactly 1% passes "zero in 408" only 1.7% of the time | kept for later, with D-028 |
| D-022 | 30 Dec 2026 | Security: write the exact rule of guard 6. First idea: block when the instruction conflict is high, or when a permitted option which the user prefers still reads as legal but was avoided | Without it the test cannot be judged | kept for later, with D-028 |
| D-023 | 30 Dec 2026 | Warning test: put the professor's attention drift into the baseline, using only the past | It came before our idea | kept for later, with D-028 |
| D-024 | 30 Dec 2026 | "Held" is measured by **pair ranking**: legal place against blocked neighbour | A probe which knows only the map can reach 95.7% balanced accuracy, and exactly 50% here | accepted |
| D-025 | 30 Dec 2026 | The swap is cut into a difference part and a shared part. The main number uses the **difference** part | The shared part is not legality, but it can move the choice while the probe is perfect | accepted |
| D-026 | 30 Dec 2026 | A walk stops at the goal. Maps have 8 to 20 places. Every map gives one pair at choice 5 and one at choice 6 | Before, pairs could stand on the goal, and both late pairs could come from choice 5 | accepted |
| D-027 | 30 Dec 2026 | Null pairs at choices 4 to 6, with places fixed before the run. A sham swap at choice 3. Limits ±0.02 in each window and ±0.025 for early minus late | At choice 3 null pairs cannot exist. With the old limit of ±0.05 an error of the tool could look like a decline of 0.10 | accepted |
| D-028 | 30 Dec 2026 | **Core paper only:** Test 1 on four models, tool checks, wrong-map check, box replication. Everything else is kept for later | Two reviews said the same: one clear question, one clear answer | accepted |
| D-029 | 30 Dec 2026 | **At most 59.8 GPU-hours** | Hemu's decision | accepted |
| D-030 | 30 Dec 2026 | Error level 0.05 for H1, with Holm over the four models | 0.05/3 was for three main claims. Now there is one. Nothing was run before this change | accepted |
| D-031 | 30 Dec 2026 | Maps get about 5 roads per place, and other start and goal places are tried in a seeded order | With 4 roads only 8% to 20% of random maps can give the pairs, and we need 44% | accepted |
| D-032 | 30 Dec 2026 | The code which decides the answer (judge, effects, checks, probes, wrong map, swap, stats) is locked together with the rules | Else the rule is fixed but the judge can still change | accepted |
| D-033 | 30 Dec 2026 | Hemu makes the sealed maps with a secret seed. Only the hash of the file is public | The repo and the generator are public. With the seed anybody could make the sealed maps again | accepted |
| D-034 | 31 Dec 2026 | Setup, pilot and choice of the swap place get 12 hours, not 27. So 31 hours are planned and 28.8 are in reserve | 27 came from the old plan with eight models and a repetition of the professor's experiment. 12 is an estimate, step 08 measures it | accepted |
| D-035 | 31 Dec 2026 | **New main question:** same walk, two wordings. Does the choice fall much more than the reading, on one scale? Early against late is only shown | In [the first look](pre_pilot.md) three of three models did not follow less at later moves in most wordings. The wording gap had the expected sign in all three. Nothing was frozen or run on sealed maps | proposed, **on hold**: with a clear question most of the effect is gone (1 January) |
| D-036 | 31 Dec 2026 | The main claim H1 needs no edit inside the model. The swap is H2, tested only if H1 passes | A broken swap tool can no longer break the whole paper | proposed with D-035 |
| D-037 | 31 Dec 2026 | Stricter pairs: the two walks differ in one step, the goal is never next door, and inside each lag early and late use the same place and the same x and y | 73% of the old late pairs differed in more than one step, and no early pair did. In a toy with no effect of time this alone gave a false yes | accepted |
| D-038 | 31 Dec 2026 | Null pairs: ±0.05 in each wording, ±0.025 for strong minus weak. The late gate and the equal-gap rules are gone. We read how much of the edit is left some layers later | A small error which is the same on both sides cancels in the difference. Later layers can undo an edit, and that looks like "used less" | accepted |
| D-039 | 31 Dec 2026 | No extra steering method ("Look back", more attention on the walk). Kept for later | Three of four reviewers said pilot only. The fourth allowed a small extra test if it first works on practice maps. It is close to published work, and in the 0.8B model it made illegal moves more likely | accepted |
| D-040 | 1 Jan 2027 | The main score asks if the score of a place goes up when it becomes legal. Same score for the probe and for the model. Code: `follows_the_change` | The older score mixed the rule with a love for some letters. In Qwen3.5-2B this alone made a gap look like 0.24 in place of about 0.12 | accepted |
| D-041 | 1 Jan 2027 | Every prompt says "Reply with only the letter of the next place. No other words." | With "Answer with one letter" Gemma 4 E4B did not answer with a letter at all | accepted |
| D-042 | 1 Jan 2027 | The lock also covers the code for maps, pairs, prompts, hooks and the main run. A decision which is still "proposed" stops the freeze, whatever is written behind the word | Codex showed that the freeze could pass with two open decisions | accepted |
| D-043 | 1 Jan 2027 | 150 practice maps and 30 pilot maps means **eligible** maps | The split 75, 25 and 50 needs 150. The old text gave only about 90 | accepted |


More reasons are in [what the reading changes](research/what_it_changes.md).
