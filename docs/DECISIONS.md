# Decisions

One line for each decision. Status is `accepted`, `proposed` or `rejected`. All `proposed` ones must be settled in ticket T-07, before the freeze. After the freeze, a change here is an amendment: give date, reason, and who had seen which results.

| No. | Date | Decision | Why | Status |
| --- | --- | --- | --- | --- |
| D-001 | 9 Dec 2026 | One paper with three tests | Agreed plan | accepted |
| D-002 | 26 Dec 2026 | Hemu leads and runs all GPU jobs. Teeyansh takes statistics, Jeffin takes security | Only Hemu has GPU access | accepted |
| D-003 | 26 Dec 2026 | Freeze moves from 21 December to 2 January | Work starts on 27 December. No sealed map has been opened | proposed |
| D-004 | 26 Dec 2026 | Repo stays private until the ICML decision | Double-blind review | proposed |
| D-005 | 26 Dec 2026 | Test 2 also reports a within-graph AUROC and a map-difficulty-only baseline (secondary) | [EsfandyariDoulabi et al.](https://arxiv.org/abs/2610.05572): pooled scores mostly read task difficulty | proposed |
| D-006 | 26 Dec 2026 | Test 3 adds a surface-only classifier, which must fail to separate the twins | [Li, Fan and Zhuang](https://arxiv.org/abs/2606.22864): probes can read the message surface | proposed |
| D-007 | 26 Dec 2026 | Attack success is reported at 10, 25, 50, 100 and 200 tries | [Nasr et al.](https://arxiv.org/abs/2510.09023): small fixed budgets are weak evidence | proposed |
| D-008 | 26 Dec 2026 | Exploratory check for places getting mixed up | [Beckmann et al.](https://arxiv.org/abs/2609.21748): failures although the map is good | proposed |
| D-009 | 26 Dec 2026 | Add an AI disclosure statement and choose a reciprocal reviewer | ICML 2027 rules | proposed |
| D-010 | 26 Dec 2026 | The GPU pilot comes first, on 30 throwaway pilot maps which never enter the 150 or the 900 | Find tool and budget problems early, without touching the real maps | accepted |
| D-011 | 26 Dec 2026 | Hemu reviews his own tickets, with proof for each box | Lead's decision | accepted |

D-005 to D-008 are extra analyses on the same runs. They do not change the three main rules and need little extra GPU time. D-005 needs several walks on the same graph, so H-04 must time it.
