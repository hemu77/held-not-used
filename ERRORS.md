# Errors log

Every mistake goes here one time, so that nobody repeats it. Newest first. Read it before each session. Adding an entry is a good thing, nobody will blame you.

Copy this block:

```text
### E-000: one-line name
- Date and who found it:
- What happened:
- Why it happened:
- Fix (PR or commit):
- Rule from now on:
```

## Open

None.

## Fixed, with the rule we learned

### E-011: the maps we planned could not give the pairs we need
- Date: 30 Dec 2026, found by trying it.
- What happened: with ordinary random maps only 8% to 20% can give all walk pairs. We need 44%. Nobody had tried it.
- Fix: about 5 roads per place, and other start and goal places (D-031).
- Rule: test a "we need at least X" on the first day, with ten lines of code.

### E-010: a good score which a stupid probe can also get
- Date: 30 Dec 2026, found by the Codex review.
- What happened: our "held" rule used balanced accuracy. A probe which knows only the roads can get 95.7%.
- Fix: pair ranking (D-024).
- Rule: for every score, first write the most stupid method you can think of, and see what it gets.

### E-009: a sign the wrong way round in a ticket
- Date: 30 Dec 2026, found by the Codex review.
- What happened: old ticket T-04 said "late minus early". The plan says early minus late. A success would have become a failure.
- Fix: step 04, with a test: from 0.30 to 0.10 is +0.20.
- Rule: write one worked number next to every formula.

### E-008: a result of the professor's paper given the wrong name
- Date: 30 Dec 2026, found while writing `docs/learn/2_professors_paper.md`.
- What happened: our plan, and the video made from it, say "probe correlations of 0.50 to 0.70". That number is the map similarity (RSA), about 0.60. The probes in the paper were 71% to 89% correct. The plan also does not mention her three interventions.
- Why: the plan was written from a short summary of the manuscript.
- Fix: D-012. The plan in `registration/` stays as it was agreed. The paper must use the right words.
- Rule: write about another paper only with that paper open.

### E-007: a big file sent in pieces came out changed
- Date: 26 Dec 2026, during repo setup.
- What happened: the video was moved in two pieces, one piece changed on the way, and the wrong file was pushed. The second commit fixed it.
- Why: the checksum was compared after the push, not before.
- Rule: compare SHA-256 before you push or use any big file. The same rule holds for activations from the cluster.

### E-006: a new repo is not visible to a tool by default
- Date: 26 Dec 2026, during repo setup.
- What happened: the GitHub connector could not create or see the new repo.
- Why: its access list covers only chosen repos.
- Fix: pushed with the owner's own git login.
- Rule: check access first (`git ls-remote`), then plan the work.

### E-005: a success claim wider than the check
- Date: 22 Dec 2026.
- What happened: the team reading list said every link was checked, but four security papers were not. They were checked later and all were correct.
- Why: one check covered two sections and the sentence covered three.
- Rule: write exactly what was checked. "Checked P1 and P2 links", not "all links".

### E-004: GPU hours copied from an older, bigger plan
- Date: 9 Dec 2026.
- What happened: the budget said 594 GPU-hours. A count from the bottom gave 246.
- Why: the number came from a nine-model plan and was never recalculated.
- Rule: any change in models or cases means recalculating `compute_gpu_hours`. A test checks that the rows add up.

### E-003: a near paper described wrongly
- Date: 9 Dec 2026.
- What happened: Arghal et al. was called correlational only. Its Appendix F really swaps activations (0 of 456 single-layer, all-layer always).
- Why: the appendix was not read.
- Rule: open the paper and its appendix before writing one sentence about it.

### E-002: a perfect swap that averages to zero
- Date: caught at design time.
- What happened: measuring towards a fixed node gives +0.8 one way and -0.8 the other way.
- Fix: always orient towards the move which is legal in the partner walk. See `preference` in `src/hnu/swap.py`.
- Rule: use the function, do not write the formula again.

### E-001: percentages hide sensitivity
- Date: caught at design time.
- What happened: the same +1 push moves the share by 0.231 from an even start and by only 0.004 from a gap of 5.
- Rule: always report the logit change next to the percentage. If only the percentage falls, say only that.

### E-012: we planned the whole paper around one idea and never looked at a model
- Date: 31 December 2026.
- What happened: the main question was "weaker at later moves". A first look on a laptop-size CPU took one afternoon, and the models did not do that. The wording of the prompt mattered much more, and our plan would have averaged over it.
- Rule: before a main question is fixed, look at real outputs of at least one real model, in more than one wording.

### E-013: True + True is not 2 in numpy
- Date: 31 December 2026.
- What happened: `(a > b) + (c > d)` on numpy booleans is "or", so a ranking score stuck at exactly 0.5 and looked like guessing.
- Rule: turn comparisons into float before you add them. A score of exactly 0.5 everywhere is a bug until you prove it is not.

### E-014: an unclear question looked like a discovery
- Date: 31 December 2026, found on 1 January 2027.
- What happened: "Answer with one letter" let the models drift into sentences or odd letters. We read this as "the model holds the rule and does not use it", and changed the main question in one evening.
- Rule: before you believe an effect, ask the same thing as clearly as you can. Look at the first words which the model really writes. And let somebody attack the idea before it becomes the plan.

### E-015: a love for letters inside the score
- Date: 1 January 2027.
- What happened: our ranking compared two letters inside one walk. A model which simply likes the letter C looks as if it breaks the rule half of the time.
- Rule: compare the same two letters in both walks of a pair (`follows_the_change`).

### E-016: one name for three different mistakes
- Date: 2 January 2027, found by a reviewer.
- What happened: we counted every wrong place which was not visited as "no road". In Gemma 4 E2B more than half of them were jumps straight to the goal, and in Qwen3.5-2B many were letters which are not on the map.
- Rule: print the raw answers and sort them by kind before you give a mistake a name.

### E-017: two heavy programs in a small memory
- Date: 1 January 2027.
- What happened: a report ran next to a model run. The system stopped the run four times and we lost hours.
- Rule: save after every map, let a run go on where it stopped, and run nothing heavy next to it.
