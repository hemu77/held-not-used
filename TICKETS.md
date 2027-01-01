# The work, in order

One core paper, 16 steps. The rules are in [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md). Each step is one GitHub issue.

**In one sentence:** build and test everything on a laptop (01 to 06), try it on a GPU with practice maps (07 to 09), lock the rules (10), run the real maps one time (11 and 12), read the answer (13 and 14), write and submit (15 and 16).

> **The main question is ON HOLD since 1 January 2027.** Work only on **01, 02 (pairs and null pairs, no wordings), 03 and 07**. Every version of the paper needs these. Do not start 04, 05, 06 or anything later until Hemu opens them. Why: [the small first look](docs/pre_pilot.md).

**GPU:** at most **59.8 hours**. **31 are planned:** 12 for steps 07 to 09, 17 for step 11 and 2 for step 12. The other 28.8 are a reserve, only with a yes from Hemu.

```mermaid
flowchart LR
  S01[01 Maps] --> S02[02 Pairs and wordings]
  S02 --> S04[04 Scores]
  S02 --> S05[05 Probes]
  S04 --> S06[06 Judge and power]
  S05 --> S06
  S03[03 Hook engine] --> S08
  S02 --> S08
  S04 --> S08
  S05 --> S08
  S02 --> S07
  S03 --> S07
  S07[07 GPU and models] --> S08[08 Pilot]
  S08 --> S09[09 Fix wordings and swap place]
  S06 --> S09
  S06 --> S10[10 Freeze]
  S09 --> S10
  S10 --> S11[11 Main run]
  S10 --> S12[12 Boxes]
  S11 --> S13[13 Wrong map?]
  S11 --> S14[14 The answer]
  S12 --> S14
  S13 --> S14
  S14 --> S15[15 Write]
  S15 --> S16[16 Submit]
  classDef gpu fill:#7a1f1f,color:#fff
  class S07,S08,S09,S11,S12 gpu
```

Red boxes need a GPU.

| Step | Work | Issue | Owner | Needs | GPU | Finish by | Last safe day |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **01** | [Map generator](#step-01) | [#4](https://github.com/hemu77/held-not-used/issues/4) | Teeyansh | - | no | Fri 1 Jan | 4 Jan |
| **02** | [Walk pairs and the eight wordings](#step-02) | [#6](https://github.com/hemu77/held-not-used/issues/6) | Teeyansh | 01 | no | Sun 3 Jan | 6 Jan |
| **03** | [Hook engine: read and swap inside a model](#step-03) | [#5](https://github.com/hemu77/held-not-used/issues/5) | Hemu | - | no | Mon 4 Jan | 7 Jan |
| **04** | [Following score, swap score and tool checks](#step-04) | [#9](https://github.com/hemu77/held-not-used/issues/9) | Jeffin | 02 | no | Mon 4 Jan | 7 Jan |
| **05** | [Probes: is legality held?](#step-05) | [#11](https://github.com/hemu77/held-not-used/issues/11) | Teeyansh | 02 | no | Tue 5 Jan | 8 Jan |
| **06** | [The judge for H1 and H2, and its power](#step-06) | [#12](https://github.com/hemu77/held-not-used/issues/12) | Teeyansh and Jeffin | 04, 05 | no | Wed 6 Jan | 9 Jan |
| **07** | [GPU access and the four models](#step-07) | [#1](https://github.com/hemu77/held-not-used/issues/1) | Hemu | 02, 03 | part of the 12 hours | when a GPU is there | 9 Jan |
| **08** | [Pilot: the first GPU run](#step-08) | [#7](https://github.com/hemu77/held-not-used/issues/7) | Hemu | 02, 03, 04, 05, 07 | part of the 12 hours | 1 day after step 07 | 11 Jan |
| **09** | [Fix the two wordings and the swap place](#step-09) | [#13](https://github.com/hemu77/held-not-used/issues/13) | Hemu | 05, 06, 08 | rest of the 12 hours | 1 to 2 days after step 08 | 13 Jan |
| **10** | [Freeze the rules](#step-10) | [#15](https://github.com/hemu77/held-not-used/issues/15) | Hemu | 01, 02, 03, 04, 05, 06, 09 | no | same day as step 09 | 14 Jan |
| **11** | [Main run on the sealed maps](#step-11) | [#17](https://github.com/hemu77/held-not-used/issues/17) | Hemu | 10 | 17 hours | 1 to 2 days after step 10 | 16 Jan |
| **12** | [Box replication](#step-12) | [#26](https://github.com/hemu77/held-not-used/issues/26) | Hemu | 10 | 2 hours | same days as step 11 | 16 Jan |
| **13** | [The other story: is the map wrong?](#step-13) | [#23](https://github.com/hemu77/held-not-used/issues/23) | Jeffin | 05, 11 | no | 1 day after step 11 | 17 Jan |
| **14** | [The answer: judge, Figure 1 and tables](#step-14) | [#30](https://github.com/hemu77/held-not-used/issues/30) | Teeyansh | 06, 11, 12, 13 | no | same day as step 13 | 17 Jan |
| **15** | [Write the paper](#step-15) | [#32](https://github.com/hemu77/held-not-used/issues/32) | Teeyansh and Jeffin | 14 | no | start on 7 Jan, full draft 2 days after step 14 | 19 Jan |
| **16** | [Attack our own paper, then submit](#step-16) | [#35](https://github.com/hemu77/held-not-used/issues/35) | Hemu | 15 | no | 2 days after step 15 | 21 Jan |

## The three days which decide

| Day | Question | If the answer is no |
| --- | --- | --- |
| **Sat 9 Jan** | Do we have a GPU and pinned models? | We do not reach ICML in an honest way. Finish the work calmly and send it to the next venue |
| **Thu 14 Jan** | Are the rules frozen? The abstract and the author list are also due today | Submit the abstract anyway, and decide on 17 January. A paper can still be withdrawn |
| **Sun 17 Jan** | Is the answer there? | Submit only what is complete. An unresolved test is written as unresolved |

"Last safe day" is counted back from ICML's deadline on 22 January. It has almost no spare time. The hours and days are estimates until step 08 measures them.

## Who does what

| Person | Steps |
| --- | --- |
| Hemu | 03, 07, 08, 09, 10, 11, 12, 16. All GPU runs |
| Teeyansh | 01, 02, 05, the judge in 06, 14, 15 |
| Jeffin | 04, the second judge and the power table in 06, the code of 12 and 13 before the freeze, 13, 15. The security test is kept for a later paper, see [`docs/later/`](docs/later/README.md) |

## Rules for every step

1. Read the step, then the part of the core plan which it names.
2. One step, one branch, one pull request. Write `Closes #issue`.
3. Put proof next to every "done when" box: a test name, a number, a picture.
4. Stuck for 30 minutes? Ask in the issue.

---

## Phase A. Build on the laptop, no GPU

Steps 01 and 03 start now, at the same time. Nobody waits for the GPU.

<a id="step-01"></a>

### Step 01. Map generator

| | |
| --- | --- |
| Issue | [#4](https://github.com/hemu77/held-not-used/issues/4) |
| Owner | **Teeyansh** |
| Checks the work | Jeffin |
| Finish by | **Fri 1 Jan** |
| Last safe day | 4 Jan |
| Needs first | nothing, start now |
| Opens the door for | [Step 02](#step-02), [Step 10](#step-10) |
| Runs on | laptop CPU |

**In simple words.** Our whole paper runs on small maps. You write the program which makes them: 150 practice maps on which we may try anything, and 900 sealed maps which nobody opens before the rules are frozen. Like mock papers and the real exam.

**Why.** Not every map can give the walk pairs we need. If too few can, the main run stops. This was tested on 30 December: with about 4 roads per place only 8% to 20% of random maps work. The new pairs are stricter (same question, longer walk). In a test on 31 December, with average degree 5 and up to 40 start and goal tries, 719 to 740 of 900 maps worked. We need 400.

**Do this**

1. Read `registration/CORE_PLAN.md` section 3 and `src/hnu/graphs.py`. Build on `legal_moves` and `walks`. `matched_pairs` finds all pairs, and you keep only those which follow the stricter rule.
2. Write `src/hnu/generate.py`. Input: a seed and `configs/registered.yaml`. Output: connected maps with 8 to 20 places, average degree 5 (so 12 places have 30 roads), a start, a goal and shuffled place names. Three types: random, grid-like, ring-like.
3. Write `eligible(map, plan)`. The four pairs: (choice 3, lag 1), (choice 4, lag 2) and the two late pairs of plan a or b. The two walks differ in **one step**. Inside each lag, the early and the late pair have the same current place, the same two places x and y and the same number of blocked neighbours. The goal is never a neighbour of the current place. Also null pairs which differ in one step at choices 4, 5 and 6. A seeded coin gives the plan. Only the map decides, never a model.
4. If a start and goal do not work, try others in a seeded order, up to 40 in total. If none works, keep the map and mark it "not eligible".
5. Make maps until you have **150 eligible** practice maps and 30 eligible pilot maps, and commit them in `registration/`. The 900 sealed maps stay 900, eligible or not. Put the practice seed into `configs/registered.yaml`. The pilot seed is the text "<seed>-pilot".
6. **Hemu** runs the same command with a secret seed for the 900 sealed maps. The file goes to `data/sealed.json`, which git ignores. Only its SHA-256 goes into `registration/graphs.json`, written like {"files": {"sealed.json": "..."}}. The secret seed is published after step 11.
7. Write files as bytes. Else Windows changes the line ends, and then the hash.

**Files:** `src/hnu/generate.py`, `tests/test_generate.py`, `registration/graphs.json`, `configs/registered.yaml`

**Done when**

- [ ] Same seed gives the same file on Windows and on Linux. The expected hash is in a test, and GitHub runs it on both.
- [ ] All maps are connected, have 8 to 20 places, and no map is in two sets. A test shows it.
- [ ] Exactly 150 eligible practice maps and 30 eligible pilot maps. The pull request says how many were tried. A test checks the one-step rule and the same-places rule on every pair. The table by size and type is in the pull request.
- [ ] `open_sealed` refuses the sealed file before the freeze. A test shows it.
- [ ] Making all maps takes under 10 minutes on a laptop.
- [ ] `uv run hnu check` is green

**Do not:** Looking at a model answer before you decide which maps count. Putting the sealed maps into git. Making place A always the start.

**Read first:** [Vafa et al. (2024)](docs/research/2_maps_and_planning.md#vafa), [Kowalyshyn et al. (2026)](docs/research/2_maps_and_planning.md#kowalyshyn)

<a id="step-02"></a>

### Step 02. Walk pairs and the eight wordings

| | |
| --- | --- |
| Issue | [#6](https://github.com/hemu77/held-not-used/issues/6) |
| Owner | **Teeyansh** |
| Checks the work | Jeffin |
| Finish by | **Sun 3 Jan** |
| Last safe day | 6 Jan |
| Needs first | [Step 01](#step-01) |
| Opens the door for | [Step 04](#step-04), [Step 05](#step-05), [Step 07](#step-07), [Step 08](#step-08), [Step 10](#step-10) |
| Runs on | laptop CPU |

**In simple words.** One walk goes A, B, C. Another goes A, D, C. Same map, same place, but another move is legal. You pick such pairs, and you write the same walk in **eight different wordings**. This step is now the heart of the paper.

**Why.** In our small test the wording decided almost everything. The same model followed the rule well with "A -> B -> C ->" and badly with "Your walk so far: A, B, C". See [the pre-pilot](docs/pre_pilot.md).

**Do this**

1. Write code which picks, for each eligible map, exactly four pairs with a fixed seed: (3, lag 1), (4, lag 2) and the two late pairs of its plan. Run it on the practice maps now. Step 11 runs it on the sealed maps.
2. Pick **null pairs**: two histories to the same place with the same legal moves (`null_pairs`). They exist only at choices 4, 5 and 6. The two walks differ in one step. Compare one legal place and one blocked neighbour, chosen by the seed before any run.
3. **On hold, do not start this point:** write the bank of **eight wordings** in `configs/prompts/`. Start from the eight in `scripts/pre_pilot.py`. Each has the same map, walk, rule and goal, and ends just before the place name. The bank is closed after step 08.
4. Write the token check: in each of the four models every place name is one single token, with and without a space before it. Step 07 runs it with the real tokenizers.
5. Write the prompt for the free walks (one walk per map and wording, always the most likely move, at most 20 moves).
6. List small differences between the two walks, such as the order of the names. Use the same order of roads for both walks, shuffle the names, and use both directions.

**Files:** `src/hnu/pairs.py`, `src/hnu/prompts.py`, `configs/prompts/`, `tests/test_pairs.py`

**Done when**

- [ ] 400 test maps and two wordings give 6,400 matched-pair prompts per model and 25,600 for four. A test shows it. Null pairs and the other six wordings are counted beside it.
- [ ] For every pair a test checks: same place, same choice, one step differs, same number of legal and blocked neighbours, equal lag, goal not in the walk and not next door.
- [ ] Null pairs have the same legal moves and differ in one step. There are none at choice 3.
- [ ] One example of each wording is in the pull request, and Jeffin understood it without help.
- [ ] `uv run hnu check` is green

**Do not:** Different lag in the two directions. A wording which tells more facts than the others. Changing the bank after you saw the results. Choosing pairs by hand.

**Read first:** [Kowalyshyn et al. (2026)](docs/research/2_maps_and_planning.md#kowalyshyn), [Zhang and Nanda (2024)](docs/research/3_probes_and_swaps.md#zhang_patch), [Mouseli and Moayedi (2026)](docs/research/1_held_or_used.md#mouseli2026)

<a id="step-03"></a>

### Step 03. Hook engine: read and swap inside a model

| | |
| --- | --- |
| Issue | [#5](https://github.com/hemu77/held-not-used/issues/5) |
| Owner | **Hemu** |
| Checks the work | Hemu, with the plan reviewer |
| Finish by | **Mon 4 Jan** |
| Last safe day | 7 Jan |
| Needs first | nothing, start now |
| Opens the door for | [Step 07](#step-07), [Step 08](#step-08), [Step 10](#step-10) |
| Runs on | laptop CPU, tiny random models. `uv sync --extra cpu` brings torch |

**In simple words.** You build the tool which opens the model, reads the numbers at one layer and one token, changes a small part and lets the model go on.

**Why.** A silent bug here makes a beautiful wrong paper. So the tool must agree with simple maths before it touches a real model. We tried this step once on 30 December, and it works for both model families. **Read [the hook notes](docs/hook_notes.md) first.** They have ten traps with their fixes.

**Do this**

1. Write `src/hnu/hooks.py`: `read(layer)`, `swap(layer, edit)` and `next_scores(names)` for one token position.
2. Use the edits from `split_swap`: difference, shared, both. Add whole place, and a random direction of equal size. Also read the state some layers **after** the edit: how much of the new reading is still there?
3. Load the text classes. For Gemma pass the `key_mapping` from the notes, and stop if any weight is missing. Pass `enable_thinking=False` for every model. Record model, tokenizer and code versions in the run manifest.
4. Handle both families: Qwen3.5 has recurrent layers, Gemma 4 shares keys and values between layers.
5. Test with tiny random models with the same architecture. No download is needed. Mark these tests with `torch` and add them to CI, as the notes say.

**Files:** `src/hnu/hooks.py`, `tests/test_hooks.py`, `.github/workflows/ci.yml`

**Done when**

- [ ] An edit which changes nothing gives exactly the same scores.
- [ ] Hook results agree with `src/hnu/swap.py` to 1e-5 on random inputs, for all edits.
- [ ] Cached run and full run agree, for no edit and for a real edit, within 1e-5 in float32.
- [ ] Both tiny architectures pass on CPU in under two minutes.
- [ ] A run without a pinned model revision refuses to start.
- [ ] `uv run hnu check` is green

**Do not:** Editing the output of the layer in one model and the input in the other. Counting token positions by hand.

**Read first:** [Heimersheim and Nanda (2024)](docs/research/3_probes_and_swaps.md#heimersheim), [Makelov et al. (2024)](docs/research/3_probes_and_swaps.md#makelov), [Fiotto-Kaufman et al. (2025)](docs/research/3_probes_and_swaps.md#fiotto2025nnsight), [Zeng et al. (2026)](docs/research/4_state_and_hybrids.md#zeng_query)

<a id="step-04"></a>

### Step 04. Following score, swap score and tool checks

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#9](https://github.com/hemu77/held-not-used/issues/9) |
| Owner | **Jeffin** |
| Checks the work | Teeyansh |
| Finish by | **Mon 4 Jan** |
| Last safe day | 7 Jan |
| Needs first | [Step 02](#step-02) |
| Opens the door for | [Step 06](#step-06), [Step 08](#step-08), [Step 10](#step-10) |
| Runs on | laptop CPU, toy model |

**In simple words.** Two numbers. First: does the choice follow the rule when the walk changes? Second: does it follow when we change only the legality inside the model? You write both, and the checks which tell if our tool works.

**Why.** A wrong sign or a wrong order of averages can turn a yes into a no.

**Do this**

1. Write **choice ranking**: how often do the model's own scores put the legal place above the blocked one? Use `ranking_accuracy` in `stats.py`, the same as for the probe. It needs no edit. This is the number of H1. Beside it write **following**: q = P(x) / (P(x) + P(y)), with x legal minus with x blocked.
2. Write the swap effect with `src/hnu/swap.py`: q after minus q before, oriented to the partner walk. This is the number of H2.
3. Average in this order: two walks, choices inside each window, the two windows, then all maps equally. The fall is **strong minus weak** inside each map.
4. Report the difference part as the main number. Beside it: shared part, both, whole place, random direction.
5. Report also: top choice legal or not, probability of visited places and of places without a road, the logits, and P(x) + P(y).
6. Write the checks of `CORE_PLAN.md` section 5. Each returns pass, fail or not possible, with a reason.
7. For null pairs, put the blocked place on top of q.

**Files:** `src/hnu/effects.py`, `src/hnu/checks.py`, `tests/test_effects.py`

**Done when**

- [ ] Fake choice ranking of 0.90 (strong) and 0.40 (weak) gives a fall of **+0.50**. A model which prefers the blocked place gives a number below 0.5. Tests show both.
- [ ] A perfect swap gives +0.8 in both directions, and no effect gives 0.
- [ ] The toy where only the shared part moves the choice gives 0 in the main number.
- [ ] A test with unequal counts fails if somebody changes the order of averages.
- [ ] Missing and failed cases are counted and shown.
- [ ] `uv run hnu check` is green

**Do not:** Weak minus strong. Averaging over prompts in place of maps. Dropping failed cases silently.

**Read first:** [Makelov et al. (2024)](docs/research/3_probes_and_swaps.md#makelov), [Heimersheim and Nanda (2024)](docs/research/3_probes_and_swaps.md#heimersheim), [Fadnavis et al. (2026)](docs/research/3_probes_and_swaps.md#fadnavis2026angle)

<a id="step-05"></a>

### Step 05. Probes: is legality held?

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#11](https://github.com/hemu77/held-not-used/issues/11) |
| Owner | **Teeyansh** |
| Checks the work | Hemu |
| Finish by | **Tue 5 Jan** |
| Last safe day | 8 Jan |
| Needs first | [Step 02](#step-02) |
| Opens the door for | [Step 06](#step-06), [Step 08](#step-08), [Step 09](#step-09), [Step 10](#step-10), [Step 13](#step-13) |
| Runs on | laptop CPU, toy first. Real activity comes from step 08 |

**In simple words.** A probe is a small detector. It looks at the numbers inside the model and says which place is legal. You build it on the toy now. In step 09 the same code runs on real activity.

**Why.** "Held" is half of our title, and it is easy to fool ourselves here.

**Do this**

1. Write the probe `score = h W e(place)` for three things: road, visited, legal. Split the 150 practice maps one time by a seed: 75 to fit, 25 to choose the layer, 50 to test. Besides the pairs, use random legal walks for the fit.
2. Main score: **pair ranking** (`ranking_accuracy` in `stats.py`), in both wordings.
3. Add the coming-answer check: the same ranking from the model's own next-token scores, in the same table.
4. Add controls: random labels for each name, a baseline which sees only the text.
5. Fit one probe for each wording, on the same maps. Then try each probe on the other wording.
6. Report the margin, not only right or wrong.

**Files:** `src/hnu/probes.py`, `tests/test_probes.py`, `configs/probes.yaml`

**Done when**

- [ ] On the toy the probe finds the planted direction. On noise it stays near 0.5.
- [ ] A probe which knows only the roads gets exactly 0.5 in pair ranking. A test shows it.
- [ ] A test fails if one map is in two splits.
- [ ] One command makes the full table from a saved activity file.
- [ ] `uv run hnu check` is green

**Do not:** Splitting by prompt. Saying "the model uses it" because a probe can read it.

**Read first:** [Belinkov (2022)](docs/research/3_probes_and_swaps.md#belinkov), [Hewitt and Liang (2019)](docs/research/3_probes_and_swaps.md#hewitt), [Ravulapalli and Chadha (2026)](docs/research/1_held_or_used.md#ravulapalli2026training)

<a id="step-06"></a>

### Step 06. The judge for H1 and H2, and its power

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#12](https://github.com/hemu77/held-not-used/issues/12) |
| Owner | **Teeyansh and Jeffin** |
| Checks the work | each other |
| Finish by | **Wed 6 Jan** |
| Last safe day | 9 Jan |
| Needs first | [Step 04](#step-04), [Step 05](#step-05) |
| Opens the door for | [Step 09](#step-09), [Step 10](#step-10), [Step 14](#step-14) |
| Runs on | laptop CPU |

**In simple words.** This is the judge. It takes all numbers and says yes, no or unresolved, by rules which we fix before we see any result. Then you test the judge with made-up data: how often is it wrong, and how often does it catch a real effect?

**Why.** The judge is the only place where the answer is decided. One wrong line there, and the whole paper is wrong.

**Do this**

1. **Teeyansh** writes the bootstrap over whole maps and the two rules of `CORE_PLAN.md` section 6. H2 is opened only if H1 passed.
2. A missing check is `None` and counts as p = 1. Use `holm_reject`.
3. Test the judge with the hard case of Codex: each map gives 7/8 with a chance of 6/7, else 0, so the true mean is exactly 0.75. With 400 maps and two such models a simple percentile bootstrap says a false yes in 6.3%. It must be at most 5%.
4. **Jeffin** writes the same judge a second time, only from the text of the rule, without looking at your code. Both must agree on ten made-up data sets.
5. Stress-test with no real effect, with rare maps and with missing checks. Report the true error rate.
6. **Jeffin** makes the power table: fall of the choice 0.15, 0.25 and 0.50, fall of the probe 0.00, 0.05 and 0.10, several noise levels. Say if 400 maps are enough.

**Files:** `src/hnu/judge.py`, `tests/test_judge.py`, `docs/power.md`

**Done when**

- [ ] The two judges agree on all ten data sets.
- [ ] With no effect, a false yes happens in at most 5% of at least 2,000 simulations, or the page says honestly how often.
- [ ] Each rule has its own test: small fall, reading falls nearly as much, reading under 0.75, missing model, failed gate. A failed gate stops H2 and never H1.
- [ ] `docs/power.md` has the table. Step 09 adds the measured noise and the sentence "We use N maps because ...".
- [ ] `uv run hnu check` is green

**Do not:** Removing a failed model from the four. Saying "equal" because we saw no difference.

**Read first:** [Miller (2024)](docs/research/5_warning_and_statistics.md#miller), [Lakens et al. (2018)](docs/research/5_warning_and_statistics.md#lakens2018tost)

---

## Phase B. First GPU work: practice maps only

**The GPU comes in here, at step 07.** No sealed map is touched.

<a id="step-07"></a>

### Step 07. GPU access and the four models

| | |
| --- | --- |
| Issue | [#1](https://github.com/hemu77/held-not-used/issues/1) |
| Owner | **Hemu** |
| Checks the work | Hemu |
| Finish by | **when a GPU is there** |
| Last safe day | 9 Jan |
| Needs first | [Step 02](#step-02), [Step 03](#step-03) |
| Opens the door for | [Step 08](#step-08) |
| Runs on | any GPU machine. Access and downloads can start now, before steps 02 and 03, **part of the 12 hours** |

**In simple words.** Get one GPU and download the four models. The exact versions are already written in `configs/models.yaml`.

**Why.** **This is the only step which can stop the paper.** Without a GPU by 9 or 10 January we do not reach ICML, and the paper goes to the next venue.

**Do this**

1. Fill the table in `docs/gpu_runbook.md`: which machine, card, memory, longest job. No account names.
2. Best is one card with 24 GB or more. The largest model has 16 GB of weights.
3. Run `uv sync --extra gpu`. Download the four models at the revisions of `configs/models.yaml`. They are open, no form and no login.
4. Run the token check of step 02 with the real tokenizers.
5. Meanwhile, the laptop card (8 GB) can hold only Qwen3.5-2B (4.6 GB). Use it to try the tool, one prompt at a time.

**Files:** `docs/gpu_runbook.md`

**Done when**

- [ ] All four models load at the pinned revision, and no weight is missing.
- [ ] Each model answers one legal-move question. Write down right or wrong. An empty edit changes nothing.
- [ ] Every place name and code is one token in all four models.
- [ ] `uv run hnu check` is green

**Do not:** Using "main" as the version. It can change tomorrow. Writing an account name into the repo.

**Read first:** [Gemma Team (2026)](docs/research/4_state_and_hybrids.md#gemma4)

<a id="step-08"></a>

### Step 08. Pilot: the first GPU run

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#7](https://github.com/hemu77/held-not-used/issues/7) |
| Owner | **Hemu** |
| Checks the work | Hemu, with the plan reviewer |
| Finish by | **1 day after step 07** |
| Last safe day | 11 Jan |
| Needs first | [Step 02](#step-02), [Step 03](#step-03), [Step 04](#step-04), [Step 05](#step-05), [Step 07](#step-07) |
| Opens the door for | [Step 09](#step-09) |
| Runs on | GPU, **part of the 12 hours** |

**In simple words.** The first GPU run, on 30 throwaway maps. We want to know three things: does the tool work, how long does it take, and what do the eight wordings do in each model?

**Why.** Nothing is timed on a GPU yet. And only three of the four models were looked at before, on a CPU, with few maps.

**Do this**

1. First **one** unit: one map, one model, the empty edit and the whole-place swap. Look at every number by eye.
2. Then 30 pilot maps with all four models. Save the activity at all layers, once. Make the **wording table**: choice ranking, following, top choice legal, probability on place names, for all eight wordings.
3. Close the wording bank. Then save the activity of the 150 practice maps once, for all eight wordings. Fit a first probe with step 05.
4. Now time one unit with **all** edits, and null pairs. Measure seconds, memory and output size. Recalculate the hours of steps 09, 11 and 12.

**Files:** `scripts/run_pilot.py`, `runs/registry.csv`, `docs/pilot.md`

**Done when**

- [ ] `docs/pilot.md` has the timing table and the new total. It is under 31 hours, or it says what we cut.
- [ ] The wording table is there for all four models. At least one wording gives a choice ranking above 0.85 in each model. If not, stop and tell the team.
- [ ] In the best wording, the whole-place swap moves the choice at some layer.
- [ ] Each run has a line in `runs/registry.csv` with its hours.
- [ ] `uv run hnu check` is green

**Do not:** Calling pilot numbers a result. Saving only averages. Running the same activity two times.

**Read first:** [Arghal et al. (2026)](docs/research/1_held_or_used.md#arghal), [Zeng et al. (2026)](docs/research/4_state_and_hybrids.md#zeng_query)

<a id="step-09"></a>

### Step 09. Fix the two wordings and the swap place

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#13](https://github.com/hemu77/held-not-used/issues/13) |
| Owner | **Hemu** |
| Checks the work | Teeyansh |
| Finish by | **1 to 2 days after step 08** |
| Last safe day | 13 Jan |
| Needs first | [Step 05](#step-05), [Step 06](#step-06), [Step 08](#step-08) |
| Opens the door for | [Step 10](#step-10) |
| Runs on | GPU, short. Probes on CPU, **rest of the 12 hours** |

**In simple words.** On practice maps we choose, for each model, the strong wording, the weak wording and the layer where we cut. After this they never change.

**Why.** If we chose it on the final maps, we would fool ourselves.

**Do this**

1. On the 50 practice test maps, take the wording with the highest and the one with the lowest choice ranking. Both need at least 0.80 of the probability on place names.
2. Fit the probes of step 05 for these two wordings, on the saved activity.
3. Try the swap at a few layers in the strong wording. Choose the layer with the best whole-place effect. Use the same layer for the weak wording.
4. Run the coming-answer check of `CORE_PLAN.md` section 4.
5. Write the measured noise into `docs/power.md`.

**Files:** `configs/sites.yaml`, `configs/wordings.yaml`, `docs/site_choice.md`, `docs/power.md`

**Done when**

- [ ] `configs/wordings.yaml` has the strong and the weak wording for each model, and `configs/sites.yaml` one layer, each with the reason.
- [ ] The page says for each model what H1 would say on practice maps. If fewer than three models would pass, tell the team **before** the freeze.
- [ ] The two gates pass on the 50 test maps, or the page says for which model they fail.
- [ ] GPU hours so far are at most 12, or the page says why.
- [ ] `uv run hnu check` is green

**Do not:** Choosing the layer where the probe reads best. Choose by the swap. Trying more and more layers or wordings until one looks nice.

**Read first:** [Fadnavis et al. (2026)](docs/research/3_probes_and_swaps.md#fadnavis2026angle), [Matsutani et al. (2026)](docs/research/2_maps_and_planning.md#matsutani2026fewshot), [Shih et al. (2026)](docs/research/1_held_or_used.md#shih2026)

---

## Phase C. Lock the rules

<a id="step-10"></a>

### Step 10. Freeze the rules

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#15](https://github.com/hemu77/held-not-used/issues/15) |
| Owner | **Hemu** |
| Checks the work | Teeyansh and Jeffin |
| Finish by | **same day as step 09** |
| Last safe day | 14 Jan |
| Needs first | [Step 01](#step-01), [Step 02](#step-02), [Step 03](#step-03), [Step 04](#step-04), [Step 05](#step-05), [Step 06](#step-06), [Step 09](#step-09) |
| Opens the door for | [Step 11](#step-11), [Step 12](#step-12) |
| Runs on | laptop CPU |

**In simple words.** We write all rules, sign them with a time stamp and lock them. After this nobody can change a rule by looking at the result.

**Why.** This is the strongest answer to "you chose the rule after seeing the data".

**Do this**

1. Write the box rule into `CORE_PLAN.md` and `registered.yaml`: number of puzzles, the two wordings, limits. If `boxes.py` and the rule are not ready on 13 January, take the box part out.
2. Write `registration/REGISTRATION.md` from `CORE_PLAN.md`: final numbers, no names, no university, no repo link.
3. Run `uv run python scripts/freeze.py`. It lists every rule, file and piece of code which is still missing, `wrong_map.py` of step 13 too. Jeffin writes that one before step 10.
4. All three say yes in the pull request. Then run it with `--yes` and commit the lock.
5. Upload the text to a registry with a time stamp and an anonymous link, for example OSF. Hemu presses the button.

**Files:** `registration/REGISTRATION.md`, `registration/LOCK.json`

**Done when**

- [ ] `freeze.py` says "Ready" before the lock.
- [ ] The lock is on `main`, and all checks are green.
- [ ] The time stamp is earlier than the first sealed run.
- [ ] Jeffin searched the text for names and found none.
- [ ] `uv run hnu check` is green

**Do not:** Freezing with an open question.

**Read first:** [van Miltenburg et al. (2021)](docs/research/5_warning_and_statistics.md#miltenburg2021prereg)

---

## Phase D. The real run

<a id="step-11"></a>

### Step 11. Main run on the sealed maps

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#17](https://github.com/hemu77/held-not-used/issues/17) |
| Owner | **Hemu** |
| Checks the work | Teeyansh |
| Finish by | **1 to 2 days after step 10** |
| Last safe day | 16 Jan |
| Needs first | [Step 10](#step-10) |
| Opens the door for | [Step 13](#step-13), [Step 14](#step-14) |
| Runs on | GPU, **17 hours** |

**In simple words.** The real exam. The sealed maps open for the first time, and the four models run exactly as we wrote.

**Why.** The answer of the paper comes from here.

**Do this**

1. Open the maps only with `open_sealed`.
2. Run the smallest model first: both wordings without an edit (H1), then the swaps and gates (H2). Then the other three models.
3. Then the other six wordings on the first 100 maps, and the free walks in both wordings for step 13.
4. Save raw outputs with hashes. Look for crashes only, not for effects, until all four are finished.
5. Before each model: hours used + hours needed must be under 31.

**Files:** `scripts/run_main.py`, `runs/registry.csv`

**Done when**

- [ ] All planned prompts are counted: done, failed or not possible, with a reason.
- [ ] Every run starts from a commit after the freeze.
- [ ] Real hours are written next to the planned 17.
- [ ] `uv run hnu check` is green

**Do not:** Looking at the effect of the first model and then changing something. Running again because the number is not nice.

<a id="step-12"></a>

### Step 12. Box replication

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#26](https://github.com/hemu77/held-not-used/issues/26) |
| Owner | **Hemu** |
| Checks the work | Jeffin |
| Finish by | **same days as step 11** |
| Last safe day | 16 Jan |
| Needs first | [Step 10](#step-10) |
| Opens the door for | [Step 14](#step-14) |
| Runs on | GPU. Jeffin writes the code before step 10, **2 hours** |

**In simple words.** The same test in another small world: objects in boxes, written in two ways. If the gap appears here too, it is not only about maps. **This is the first thing we cut if time is short.**

**Why.** One world is a case. Two worlds are a better story.

**Do this**

1. **Jeffin, before step 10:** write the box prompts in two wordings and the tests on CPU.
2. Run on Qwen3.5-4B and Gemma 4 E4B.
3. The result counts only if H1 passed. It is reported in every case.

**Files:** `src/hnu/boxes.py`, `tests/test_boxes.py`

**Done when**

- [ ] Same score, same checks and same code as in the main run.
- [ ] The rule was inside the frozen text.
- [ ] `uv run hnu check` is green

**Do not:** Making new rules for the boxes after the main result.

**Read first:** [Kim and Schuster (2023)](docs/research/4_state_and_hybrids.md#kim_entity), [Zhang et al. (2026)](docs/research/4_state_and_hybrids.md#zhang2026content)

---

## Phase E. The answer

<a id="step-13"></a>

### Step 13. The other story: is the map wrong?

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#23](https://github.com/hemu77/held-not-used/issues/23) |
| Owner | **Jeffin** |
| Checks the work | Teeyansh |
| Finish by | **1 day after step 11** |
| Last safe day | 17 Jan |
| Needs first | [Step 05](#step-05), [Step 11](#step-11) |
| Opens the door for | [Step 14](#step-14) |
| Runs on | laptop CPU. Write and test the code before step 10 |

**In simple words.** Maybe the model follows its inside map perfectly, but the map is wrong. You test this with the walks where the model walked alone.

**Why.** It is the first question a reviewer will ask.

**Do this**

1. Take every illegal move of the free walks. Does the probe call the chosen place legal more often than the other illegal places at the same step?
2. Compare only places which are alike: road or no road, visited or not, and how much the model likes the name anyway.
3. Do it for both wordings. The weak wording has many mistakes, the strong one maybe too few. Then write "not resolved".
4. Count ties, missing matches and maps without mistakes.

**Files:** `src/hnu/wrong_map.py`, `tests/test_wrong_map.py`

**Done when**

- [ ] On a toy with a planted wrong map it says yes. On a toy with a right map it says no.
- [ ] The text never says "cause". It says "fits with".
- [ ] `uv run hnu check` is green

**Do not:** Forgetting that the chosen place can look legal only because it was chosen.

**Read first:** [Dubray (2026)](docs/research/2_maps_and_planning.md#dubray), [Beckmann et al. (2026)](docs/research/2_maps_and_planning.md#beckmann), [Vafa et al. (2024)](docs/research/2_maps_and_planning.md#vafa), [Balogh and Jelasity (2026)](docs/research/1_held_or_used.md#balogh)

<a id="step-14"></a>

### Step 14. The answer: judge, Figure 1 and tables

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#30](https://github.com/hemu77/held-not-used/issues/30) |
| Owner | **Teeyansh** |
| Checks the work | Hemu |
| Finish by | **same day as step 13** |
| Last safe day | 17 Jan |
| Needs first | [Step 06](#step-06), [Step 11](#step-11), [Step 12](#step-12), [Step 13](#step-13) |
| Opens the door for | [Step 15](#step-15) |
| Runs on | laptop CPU |

**In simple words.** Run the judge one time. Then make one picture which shows the answer.

**Why.** A good figure is read by everybody. The text is read by few.

**Do this**

1. **Before step 10:** write the scripts for the figure and the tables, and run them on made-up data.
2. Run `judge.py` one time on the frozen data. Save the output.
3. Figure 1: for each of the four models, probe ranking and choice ranking in the strong and in the weak wording, on one axis, with intervals. The swap effect beside it.
4. Table 1: all eight wordings. Table 2: counts, checks and p-values. One small table for early and late, boxes and wrong map.
5. Jeffin runs his second judge. Both must agree.

**Files:** `scripts/make_figure1.py`, `paper/figures/`, `paper/tables/`

**Done when**

- [ ] One command makes every number and figure again from the raw files.
- [ ] A "no" or an "unresolved" is shown at the same size as a "yes".
- [ ] Every number has a run id.
- [ ] `uv run hnu check` is green

**Do not:** Showing only the models which worked.

---

## Phase F. The paper

Writing starts on 7 January, before the results.

<a id="step-15"></a>

### Step 15. Write the paper

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#32](https://github.com/hemu77/held-not-used/issues/32) |
| Owner | **Teeyansh and Jeffin, Hemu leads** |
| Checks the work | each other |
| Finish by | **start on 7 Jan, full draft 2 days after step 14** |
| Last safe day | 19 Jan |
| Needs first | [Step 14](#step-14) |
| Opens the door for | [Step 16](#step-16) |
| Runs on | laptop |

**In simple words.** At most eight pages. The method, the related work and the limits can be written now, before any result.

**Why.** Teams which start to write after the results are late.

**Do this**

1. **From 7 January:** introduction, method, related work and limits. The story parts of the research library are your raw material.
2. **Teeyansh:** method and results. **Jeffin:** related work, limits, impact statement and AI disclosure. **Hemu:** introduction and the final voice.
3. Use only the sentences allowed in `CORE_PLAN.md` section 9 and 10.
4. Open every paper which we cite. Fix the points in the submission checklist.
5. **By 14 January:** title, abstract and author list on OpenReview.

**Files:** `paper/sections/`, `paper/refs.bib`

**Done when**

- [ ] At most 8 main pages in the official style, and the PDF check is green.
- [ ] Every citation was opened by one of us.
- [ ] No name, university, cluster or repo link in the text.
- [ ] The abstract was submitted before 14 January, 11:59 pm Anywhere on Earth.
- [ ] `uv run hnu check` is green

**Do not:** Writing "first", "novel" or "proves". Others already showed that models know and do not say, and that wording matters. Adding an author after 14 January. It is not possible.

**Read first:** [Sclar et al. (2024)](docs/research/3_probes_and_swaps.md#sclar2024format), [Yang et al. (2026)](docs/research/1_held_or_used.md#yang2026lexical), [Sudheendra and Srivastava (2026)](docs/research/1_held_or_used.md#sudheendra2026), [Pereira and Zuidema (2026)](docs/research/1_held_or_used.md#pereira2026)

<a id="step-16"></a>

### Step 16. Attack our own paper, then submit

> **On hold since 1 January 2027.** Do not start yet. The main question is open, see [the first look](docs/pre_pilot.md).

| | |
| --- | --- |
| Issue | [#35](https://github.com/hemu77/held-not-used/issues/35) |
| Owner | **Hemu** |
| Checks the work | all three |
| Finish by | **2 days after step 15** |
| Last safe day | 21 Jan |
| Needs first | [Step 15](#step-15) |
| Opens the door for | the submission |
| Runs on | laptop |

**In simple words.** For one day each of us plays the most angry reviewer. Then we fix, build an anonymous code package and submit one day early.

**Why.** What we find costs an evening. What a reviewer finds costs the paper.

**Do this**

1. Each person writes his three strongest reasons to reject. Fix or answer each one.
2. Repeat the paper search for new work since 30 December.
3. Make the anonymous code package: a fresh copy without git history, names or links.
4. Go through `docs/submission_checklist.md`. Submit on 21 January.
5. Pay the submission fee or ask for relief by 28 January, as the call says. Hemu does this himself.

**Files:** `docs/submission_checklist.md`

**Done when**

- [ ] All boxes of the checklist are ticked with a name.
- [ ] A friend who does not know the project explains the main figure correctly.
- [ ] The uploaded PDF was downloaded again and opened.
- [ ] `uv run hnu check` is green

**Do not:** Submitting in the last hour.
