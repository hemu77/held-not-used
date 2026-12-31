# Codex run for H-02 to H-04

> **On hold since 30 December 2026.** GPU access is not clear now, so do not start this run. Keep it for the day when a GPU is available, and check the dates in it again. See the state in [`CONTEXT.md`](../CONTEXT.md#state-of-the-work).

# GOAL

Finish my tickets H-02, H-03 and H-04 (PR A) in one go, in that order, and push each one to our GitHub repo when it scores 10/10. H-01 (cluster access) is already done by me, so skip it. Do not stop between tickets to ask for a "go". Stop only for the reasons in the STOP section.

# 1. WHO AND WHERE

- I am Hemu, GitHub user `hemu77`. I am the project lead and the only person with GPU access.
- Project name: **Held, Not Used**. Python package name: `hnu`.
- GitHub repo (private): https://github.com/hemu77/held-not-used, default branch `main`.
- Local folder on this Windows computer: `C:\Users\shema\Documents\held-not-used`. It is already cloned, and `git` and `gh` are already logged in as `hemu77`.
- If the folder is missing: `git clone https://github.com/hemu77/held-not-used`.
- Work only in this repo. Do not open or change my other repos.
- Commit with the git identity already set on this computer. Do not change it.

Fill these before you start (I will write them, never commit them):

```
CLUSTER_SSH   =            # ssh alias or user@host for UCLA Hoffman2
SCRATCH_DIR   =            # where models and activations go
SLURM_FLAGS   =            # account and partition flags, if needed
GPU_HOUR_CAP  = 10         # total for this whole session
```

If one of the first three is empty, finish all CPU work first and then ask me for all missing values in one message.

# 2. READ FIRST

`git pull`, then read fully: `AGENTS.md`, `CONTEXT.md`, `ERRORS.md`, tickets H-02, H-03 and H-04 in `TICKETS.md`, and sections 4, 9 and 10 of `registration/PLAN.md`. Then read `src/hnu/` and `tests/`. If this prompt and the repo differ, this prompt wins for today, except the rules in section 8.

# 3. THE PLAN IN SHORT

Paper for ICML 2027 (abstract 14 January, paper 22 January 2027). Question: as a walk on a map gets longer, does a small language model still hold which moves are legal, but act on that less?

- The model gets a graph and one rule: move to a neighbour you have not visited yet, until the goal. Such moves are called legal.
- Example: roads A-B, A-D, B-C, D-C, B-G, D-G. After A,B,C the legal move is D. After A,D,C it is B. Same map, same place, same number of steps, different history. This is a matched pair.
- Held = a probe can read legality from the hidden state on unseen graphs. Used = when we replace that part of the hidden state with the part from the matched walk, the choice moves the matching way.
- Test 1, swap: compare early choices (3 and 4) with late choices (5 and 6).
- Test 2, warning: predict the first mistake one full move ahead.
- Test 3, security: does reading the state help a guard catch a permitted action that rests on a planted lie?
- Score: q = P(d) / (P(d) + P(r)), where d is the move legal in the partner walk and r is its counterpart. Effect = q after the swap minus q before.
- Maps: 30 throwaway pilot maps (only for today), 150 practice maps, 900 sealed maps. The sealed maps open only after the rules are frozen on 2 January.
- Budget of the whole paper: 246 GPU-hours, of which 27 are for setup, timing and layer checks.
- No experiment has been run till now. Your numbers today are pilot numbers, not results.

Models, all on Hugging Face (`configs/models.yaml`): Qwen3.5-2B, Qwen3.5-4B, Gemma 4 E2B-it, Gemma 4 E4B-it (main four), Olmo 3 7B and Olmo Hybrid 7B (base models), Granite 4.2 8B, and Qwen4-35B-A3B (about 114 GB, download last).

# 4. ALL TICKETS, SO THAT YOU KNOW WHAT IS NOT YOURS

**Mine (Hemu). Do only H-02, H-03 and H-04 today:**
- H-01 (issue #1, due 27 Dec): GPU access, accounts and team entry
- H-02 (issue #3, due 28 Dec): Download and pin all eight models
- H-03 (issue #5, due 29 Dec): Hook engine: read, swap and check inside the model
- H-04 (issue #7, due 31 Dec): First GPU run: pilot, timing and practice activations
- H-05 (issue #13, due 2 Jan): Choose the final swap site for each model
- H-06 (issue #17, due 5 Jan): Main sealed run for Test 1, four models
- H-07 (issue #19, due 7 Jan): Olmo pair: attention-only against hybrid
- H-08 (issue #20, due 7 Jan): Free walks for the warning test, and Granite one time
- H-09 (issue #21, due 8 Jan): Security GPU runs: agents, guards and black-box attacks
- H-10 (issue #25, due 10 Jan): Secondary GPU runs: white-box and AgentDojo
- H-11 (issue #26, due 10 Jan): Appendix runs: box puzzle first, then the three optional checks
- H-12 (issue #35, due 21 Jan): Lead the paper: story, assembly and submission

**Teeyansh, statistics. Do not do these:**
- T-01 (issue #4, due 29 Dec): Graph generator, eligibility check and the 900 sealed graphs
- T-02 (issue #6, due 30 Dec): Matched walk pairs, visit lag and the three prompt wordings
- T-03 (issue #11, due 1 Jan): Probes: read adjacency, visited and legal from the hidden state
- T-04 (issue #9, due 31 Dec): Swap score and the three tool checks
- T-05 (issue #12, due 1 Jan): Statistics engine for H1: equivalence, bootstrap and Holm
- T-06 (issue #14, due 2 Jan): Power simulation for all three tests
- T-07 (issue #15, due 2 Jan): Freeze day: registration document and lock
- T-08 (issue #23, due 8 Jan): Two rival explanations: wrong map and too much to track
- T-09 (issue #24, due 9 Jan): Warning score, strong baseline and the H2 judge
- T-10 (issue #30, due 13 Jan): Figures 1 and 2 and the result tables
- T-11 (issue #32, due 16 Jan): Write: methods, Tests 1 and 2, and their related work

**Jeffin, security. Do not do these:**
- J-01 (issue #2, due 28 Dec): Threat model and case format
- J-02 (issue #8, due 31 Dec): Access-map world: base tasks, clean twins and honest updates
- J-03 (issue #27, due 10 Jan): Labelling guide and blind double labelling
- J-04 (issue #10, due 1 Jan): The seven defences, all with one interface
- J-05 (issue #22, due 8 Jan): Alarm limits and the 408-task harmless audit
- J-06 (issue #16, due 3 Jan): Black-box adaptive attacker inside our own test world
- J-07 (issue #18, due 6 Jan): Secondary checks: white-box attack and AgentDojo adapter
- J-08 (issue #28, due 11 Jan): Judge of H3: does our guard really add protection?
- J-09 (issue #29, due 13 Jan): Figure 3 and the security tables
- J-10 (issue #31, due 16 Jan): Write: security section, impact statement and AI disclosure
- J-11 (issue #34, due 20 Jan): Anonymous code package and release policy

**All three:** X-01, mock review.

If you need something from their tickets which does not exist yet, make the smallest stand-in inside your own files, name it `pilot_...`, and write it in the PR.

# 5. THE SWARM

Use your subagents. You are the main agent: you own the plan, merge the work, and do all git, GitHub and cluster commands yourself. Subagents never push and never submit jobs. Only one agent may edit a given file at a time.

For each ticket:

1. **Scout** (read only): lists the exact library calls, layer names and cache classes for each model family, from the installed `transformers` source code and not from memory.
2. **Test writer**: writes the tests from the acceptance boxes first. They must fail before the code exists.
3. **Builder**: writes the smallest code which passes the tests. It may not edit the tests.
4. **Breaker**: tries to break it with left and right padding, batch of 1 and many, wrong token position, bf16, a rank-one direction, long walks, and cached against full replay. Each real failure becomes a new test.
5. **Three judges** (read only, new context, they did not write anything): each one scores separately with section 6. The final score is the **lowest** of the three.

Then fix the failed points and judge again with three new judges. Repeat until 10/10.

# 6. THE 10/10 GATE

Each point is 1 or 0. No half points. A point is 1 only with proof which a judge has run or opened himself: a test name, a log line or a table. "Looks fine" is 0.

**H-03, hook engine:**

1. Identity swap: writing the same values back does not change any logit, for a tiny random model of each family and for the real models.
2. The torch swap agrees with `hnu.swap.swap_projection` to 1e-5 on random inputs, and the numerical rank (0, 1 or 2) is returned and tested.
3. Everything outside the swapped directions stays unchanged.
4. Whole-site swap at the last layer output, last token, gives exactly the partner run's logits within tolerance. This proves that the hook sits at the correct place.
5. Random-direction control has the same rank and size as the real swap, and is seeded.
6. A band of layers works, and a band of one layer gives the same answer as the single-layer hook.
7. Cached replay and full replay agree, for an identity edit and a real edit, at an early and a late choice. Set the tolerance from the difference already present with no edit, and write it in `configs/hooks.yaml` before measuring edits.
8. The hook acts on the token just before the answer, with left padding, right padding, one prompt and a batch. A test prints and checks that token.
9. Family details are handled and tested: Qwen3.5 and Olmo Hybrid recurrent and convolution states, Gemma 4 shared keys and values and per-layer inputs. A model whose hook fails is reported as failed, never skipped silently.
10. `ruff`, `mypy`, `pytest` and `scripts/guard.py` pass, GitHub CI is green, CPU tests finish in under 2 minutes, and the 30 pilot maps have their own seed and saved hash.

**H-02 and H-04 (PR A):** score = 10 x (acceptance boxes with proof) / (all boxes of that ticket in `TICKETS.md`). Only 10/10 passes. For H-04, boxes that speak about PR B do not count today.

A failed scientific check does not reduce the score if it is measured correctly and reported openly. Example: "the whole-site swap does not move the choice in Gemma" is a valid, complete finding. Hiding it is 0.

Never get a point by weakening a test, widening a tolerance after seeing the number, deleting a hard case, or changing this list. If the same point fails in 5 rounds, stop working on that ticket, push the branch as a **draft PR** with the honest score, and tell me.

# 7. THE WORK

**H-02, models** (branch `h-02-download-pin-eight`, issue #3)
- Resolve and write a fixed commit hash for all eight models in `configs/models.yaml`. No `main`.
- Pin torch, transformers (5.3 or later, for Olmo Hybrid) and nnsight as an optional `gpu` extra in `pyproject.toml`, and update `uv.lock`. Normal `uv sync` must stay CPU-light, so that CI stays fast.
- Download to `SCRATCH_DIR` on the cluster, not to this laptop. Smallest first, Qwen4 last. Check free space before that.
- Save rendered chat templates with reasoning off, and 5 sanity outputs per model, run twice.

**H-03, hook engine** (branch `h-03-hook-engine-read`, issue #5)
- `src/hnu/pilot_maps.py`: 30 connected maps with 7 to 9 places which have matched pairs at choices 3, 4, 5 and 6. Use `hnu.graphs.matched_pairs`. Own seed, saved hash.
- `src/hnu/hooks.py`: read the residual stream at one layer; swap a projection; swap the whole site; swap random directions; do the same on a band of layers; and return the gradient of the illegal-minus-legal logit gap from one backward pass (ticket T-09 needs it).
- First tiny random models on CPU for each family, then the real models on the GPU.

**H-04 PR A, first GPU run** (branch `h-04-first-gpu-run`, issue #7)
- Qwen3.5-2B on 2 maps first. Read the raw outputs. Is the answer one place name? Then 30 maps, then the other three main models.
- Run: no edit, identity, whole-site swap by layer, random directions, and a band of layers if no single layer moves the choice. The legality swap needs Teeyansh's probe, so it is not for today.
- Earlier work (Arghal et al., arXiv 2602.08964) saw 0 of 456 single-layer patches change the action, while all-layer patches always did. So a flat single-layer result is not automatically a bug.
- Time one unit of each workload in section 10 of the plan. Where the code does not exist yet, time a stand-in of the same shape and label it "stand-in". GPU-hours = 1.5 x (units x seconds per unit x cards) / 3,600.
- Check if Qwen4-35B-A3B loads on one 141 GB H200. If no H200 is free within the session, write "not tested".
- Write `docs/results/pilot.md`, and update `docs/gpu_runbook.md` and `runs/registry.csv`.
- PR B needs the 150 practice maps from Teeyansh's T-02. If T-02 is already merged in `main`, do PR B also. If not, leave the script and the exact command ready, and do not wait.

# 8. RULES WHICH NEVER CHANGE

- Never create, open or print the 900 sealed maps, or Granite's free-walk outcomes.
- The 30 pilot maps never enter the 150 or the 900.
- Never write a token, password, cluster user name or account name in a file, log, commit or PR.
- Do not create new keys, tokens or accounts, and do not change security settings.
- Do not invent a number, a citation or a test output. If it was not run, write "not run".
- Do not delete my files on the cluster. Write only inside `SCRATCH_DIR/held-not-used`.
- Do not make the repo public and do not force-push.

# 9. PERMISSION FOR THIS SESSION

- You may submit Slurm jobs for H-02, H-03 and H-04 without asking each time, up to `GPU_HOUR_CAP` in total. No single job above 3 hours.
- Before each job, write the command, card and expected hours in your log. After it, write the real hours.
- Runs start only from committed code (`hnu.runlog.write_manifest` checks this). If the cluster cannot clone the private repo, send the code with `git bundle` over ssh.
- You may push branches, open PRs and merge your own PRs for these three tickets, because I review my own tickets.

# 10. HOW TO PUSH

For each ticket: branch from fresh `main`, commit in small steps, push, open a PR with the repo's PR template and `Closes #<issue>` (for H-04 write `Part of #7`, because PR B is still open), paste the score table with proof, and wait for CI. Merge with squash **only** when the score is 10/10 and CI is green. Then `git pull` on `main` and start the next ticket. After H-03, check on GitHub that `src/hnu/hooks.py` is really on `main`.

# 11. STOP AND TELL ME ONLY IF

- login to the cluster needs my password or a phone approval, or a value in section 1 is missing
- the hours will cross `GPU_HOUR_CAP`, or a job needs more than twice the expected time
- the whole-site swap changes nothing at any layer or band, for every model
- one point fails in 5 rounds
- something would break a rule in section 8

While one part is blocked, continue with every part which is not blocked.

# 12. LAST MESSAGE TO ME

A short table: ticket, final score, PR link, merged or draft, GPU hours used. Then: what the pilot showed in 5 simple lines, what failed or was not run, and the exact next command for H-04 PR B.

Start now with section 2.
