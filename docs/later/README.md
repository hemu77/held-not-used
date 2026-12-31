# Kept for later

On 30 December 2026 Hemu decided to finish one strong core paper first (D-028). These parts are good ideas, but they are not in this paper. Nothing here blocks the core work, and nobody has to work on it before 22 January.

| Part | Question | Where it is written | What must be solved first |
| --- | --- | --- | --- |
| Warning test (old Test 2) | Can we see the first mistake one move before? | [Plan, section 5](../../registration/PLAN.md), old tickets H-08 and T-09 | It must work **within** one map, not only over all maps (D-005). Every model needs walks with and without a mistake, or the score is not defined |
| Security test (old Test 3) | Does a look inside help to catch a permitted action which rests on a lie? | [Plan, section 6](../../registration/PLAN.md), old tickets J-01 to J-09, H-09, H-10 | The rule of our guard (D-022). When records are missing, a true report and a false report look the same, so no guard can be right in both. It must beat the instruction reading alone. More harmless tasks (D-021) |
| Olmo 3 against Olmo Hybrid | Which one keeps the bigger response? | [Plan, section 4.6](../../registration/PLAN.md), old ticket H-07 | nothing, about 9 GPU-hours |
| Qwen4, reasoning mode, training timeline | Extra checks | [Plan, section 7](../../registration/PLAN.md), old ticket H-11 | nothing |

The full text of all old tickets is in [`old_tickets.md`](old_tickets.md).
