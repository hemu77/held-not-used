# Kept for later

> **2 January 2027 (D-045):** a small warning test and a small security test are in the paper again, as experiments 3 and 4. The big versions below stay here.

On 30 December 2026 Hemu decided to finish one strong core paper first (D-028). These parts are good ideas, but they are not in this paper. Nothing here blocks the core work, and nobody has to work on it before 22 January.

| Part | Question | Where it is written | What must be solved first |
| --- | --- | --- | --- |
| Warning test (old Test 2) | Can we see the first mistake one move before? | [Plan, section 5](../../registration/old/PLAN.md), old tickets H-08 and T-09 | It must work **within** one map, not only over all maps (D-005). Every model needs walks with and without a mistake, or the score is not defined |
| Security test (old Test 3) | Does a look inside help to catch a permitted action which rests on a lie? | [Plan, section 6](../../registration/old/PLAN.md), old tickets J-01 to J-09, H-09, H-10 | The rule of our guard (D-022). When records are missing, a true report and a false report look the same, so no guard can be right in both. It must beat the instruction reading alone. More harmless tasks (D-021) |
| Olmo 3 against Olmo Hybrid | Which one keeps the bigger response? | [Plan, section 4.6](../../registration/old/PLAN.md), old ticket H-07 | nothing, about 9 GPU-hours |
| Qwen4, reasoning mode, training timeline | Extra checks | [Plan, section 7](../../registration/old/PLAN.md), old ticket H-11 | nothing |
| "Look back": more attention on the walk before the move | Does it lower illegal moves? | D-039 | Published methods are close to it. It helped a little in Qwen3.5-2B with a good wording and hurt Qwen3.5-0.8B with a bad one (16 to 20 maps, by a review agent, not checked again) |
| Early against late as the main claim | Is the rule followed less at later moves? | [`first_looks.md`](../first_looks.md) | The first look says no. It needs models or walks where it happens |

The full text of all old tickets is in [`old_tickets.md`](old_tickets.md).
