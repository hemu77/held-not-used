# The work, in order

One paper, 8 steps. The rules are on one page: [`registration/CORE_PLAN.md`](registration/CORE_PLAN.md). Each step is one GitHub issue.

**In one sentence:** build on a laptop (1 to 4), practise on a GPU (5), lock the rules (6), run the sealed maps one time (7), write and submit (8).

**GPU:** at most **59.8 hours**. **25 are planned:** 8 for step 5 and 17 for step 7. More only with a yes from Hemu.

```mermaid
flowchart LR
  S1[1 Maps and walks] --> S3[3 Read and change: scores]
  S1 --> S4[4 Warn and mislead: scores]
  S1 --> S5
  S2[2 Reader] --> S5[5 Practice run]
  S3 --> S5
  S4 --> S5
  S5 --> S6[6 Lock]
  S6 --> S7[7 Main run]
  S7 --> S8[8 Write and submit]
  classDef gpu fill:#7a1f1f,color:#fff
  class S5,S7 gpu
```

Red boxes need a GPU.

| Step | Work | Issue | Owner | Needs | GPU | Finish by | Last safe day |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1** | [Maps and walks](#step-01) | [#4](https://github.com/hemu77/held-not-used/issues/4) | Teeyansh | - | no | Mon 4 Jan | 6 Jan |
| **2** | [The reader: look inside and change the inside](#step-02) | [#5](https://github.com/hemu77/held-not-used/issues/5) | Hemu | - | no | Tue 5 Jan | 7 Jan |
| **3** | [Probes and scores for experiments 1 and 2](#step-03) | [#11](https://github.com/hemu77/held-not-used/issues/11) | Teeyansh | 1 | no | Wed 6 Jan | 8 Jan |
| **4** | [Warning and false notes: experiments 3 and 4](#step-04) | [#9](https://github.com/hemu77/held-not-used/issues/9) | Jeffin | 1 | no | Wed 6 Jan | 8 Jan |
| **5** | [Practice run on the GPU](#step-05) | [#7](https://github.com/hemu77/held-not-used/issues/7) | Hemu | 1, 2, 3, 4 | 8 hours | 1 to 2 days after you have a GPU | 12 Jan |
| **6** | [Lock the rules](#step-06) | [#15](https://github.com/hemu77/held-not-used/issues/15) | Hemu | 1, 2, 3, 4, 5 | no | the day after step 5 | 13 Jan |
| **7** | [Main run on the sealed maps](#step-07) | [#17](https://github.com/hemu77/held-not-used/issues/17) | Hemu | 6 | 17 hours | 1 to 2 days after step 6 | 16 Jan |
| **8** | [Write, attack and submit](#step-08) | [#32](https://github.com/hemu77/held-not-used/issues/32) | Teeyansh and Jeffin | 7 | no | start on 7 Jan | 21 Jan |

"Last safe day" is counted back from ICML on 22 January. There is almost no spare time. **ICML is the first choice, but the paper goes out when it is complete** (D-044).

## Who does what

| Person | Steps |
| --- | --- |
| Hemu | 2, 5, 6, 7. All GPU runs. Leads 8 |
| Teeyansh | 1, 3, and the method part of 8 |
| Jeffin | 4, and the related work and limits of 8 |

## Rules for every step

1. Read the step, then the plan. It is one page.
2. One step, one branch, one pull request. Write `Closes #issue`.
3. Put proof next to every "done when" box: a test name, a number, a picture.
4. Stuck for 30 minutes? Ask in the issue.

---

## Phase A. Build on the laptop, no GPU

Steps 1 and 2 start now, at the same time.

<a id="step-01"></a>

### Step 1. Maps and walks

| | |
| --- | --- |
| Issue | [#4](https://github.com/hemu77/held-not-used/issues/4) |
| Owner | **Teeyansh** |
| Checks the work | Jeffin |
| Finish by | **Mon 4 Jan** |
| Last safe day | 6 Jan |
| Needs first | nothing, start now |
| Opens the door for | [Step 3](#step-03), [Step 4](#step-04), [Step 5](#step-05), [Step 6](#step-06) |
| Runs on | laptop CPU |

**In simple words.** Our paper runs on small maps. You write the program which makes them, and the twelve walks for each map. 150 maps are for practice. 400 are sealed: nobody opens them before the rules are locked.

**Why.** Everything else uses these walks. One wrong label here spoils all four experiments.

**Do this**

1. Read the "Setup" part of `registration/CORE_PLAN.md` and `src/hnu/graphs.py`. A working first version is in `scripts/second_look.py` (`random_map`, `random_walk`) and `one_step_pairs` next to it. Use them as your start.
2. Write `src/hnu/maps.py`. Input: a seed and `configs/registered.yaml`. Output for each map: roads, start, goal, **one pair at each of the choices 3, 4, 5 and 6** and four random legal walks. The step which differs is one or two moves before the current place (`lag` in `one_step_pairs`). Shuffle the names, so that the free place is not always the earlier letter.
3. A map counts only if it has all twelve walks. Make maps until you have 150 for practice. Say in the pull request how many you tried.
4. **Hemu** makes the 400 sealed maps with a secret seed. The file `data/sealed.json` stays out of git. The SHA-256 of **both** files, practice and sealed, goes into `registration/graphs.json`.
5. Write files as bytes. Else Windows changes the line ends, and then the hash.

**Files:** `src/hnu/maps.py`, `tests/test_maps.py`, `registration/graphs.json`, `configs/registered.yaml`

**Done when**

- [ ] Same seed, same file, on Windows and on Linux. GitHub checks both.
- [ ] For every pair a test checks: one step differs, same place now, x free and y visited and then the other way round, goal not in the walk and not next door.
- [ ] In about half of the pairs the free place is the later letter.
- [ ] No map is in two sets. `open_sealed` refuses the sealed file before the lock.
- [ ] `uv run hnu check` is green

**Do not:** Looking at a model answer to decide which maps count. Putting the sealed maps or their seed into git.

**Read first:** [Vafa et al. (2024)](docs/research/2_maps_and_planning.md#vafa), [Kowalyshyn et al. (2026)](docs/research/2_maps_and_planning.md#kowalyshyn)

<a id="step-02"></a>

### Step 2. The reader: look inside and change the inside

| | |
| --- | --- |
| Issue | [#5](https://github.com/hemu77/held-not-used/issues/5) |
| Owner | **Hemu** |
| Checks the work | Hemu, with the plan reviewer |
| Finish by | **Tue 5 Jan** |
| Last safe day | 7 Jan |
| Needs first | nothing, start now |
| Opens the door for | [Step 5](#step-05), [Step 6](#step-06) |
| Runs on | laptop CPU, tiny random models. `uv sync --extra cpu` brings torch |

**In simple words.** The tool which opens a model, saves the numbers at the last token in every layer, and can replace them in one layer.

**Why.** It exists already as the class `Reader` in `scripts/second_look.py`, and it was compared with normal runs. What is missing: **it does not run on a GPU yet**, and it has no test in CI.

**Do this**

1. Move `Reader` to `src/hnu/reader.py`. Send the tokens and the new states to the device of the model, and bring the saved states back to the CPU before `.numpy()`.
2. Move the four wordings and the three notes to `src/hnu/prompts.py`. They are in `chat` in `scripts/second_look.py` and in `note` in `scripts/third_look.py`.
3. Test with tiny random models of both families, in float32. Read [the hook notes](docs/hook_notes.md) first. They have ten traps with their fixes.
4. Save for each run: model, exact version, code commit and hours.

**Files:** `src/hnu/reader.py`, `src/hnu/prompts.py`, `tests/test_reader.py`, `.github/workflows/ci.yml`

**Done when**

- [ ] Putting the same state back changes nothing. Putting in another state changes the scores.
- [ ] Reading many prompts together gives the same scores as one by one, within 1e-5 in float32.
- [ ] Both tiny models pass in CI.
- [ ] A run without an exact model version, or with missing weights, stops.
- [ ] `uv run hnu check` is green

**Do not:** Padding on the right side. Counting token positions by hand.

**Read first:** [Heimersheim and Nanda (2024)](docs/research/3_probes_and_swaps.md#heimersheim), [Fiotto-Kaufman et al. (2025)](docs/research/3_probes_and_swaps.md#fiotto2025nnsight)

<a id="step-03"></a>

### Step 3. Probes and scores for experiments 1 and 2

| | |
| --- | --- |
| Issue | [#11](https://github.com/hemu77/held-not-used/issues/11) |
| Owner | **Teeyansh** |
| Checks the work | Hemu |
| Finish by | **Wed 6 Jan** |
| Last safe day | 8 Jan |
| Needs first | [Step 1](#step-01) |
| Opens the door for | [Step 5](#step-05), [Step 6](#step-06) |
| Runs on | laptop CPU. Saved activity from the first looks can be made with `scripts/second_look.py` |

**In simple words.** A probe is a small detector for the numbers inside. You build two: where has the model been, and where is it. Then you write the numbers of experiments 1 and 2 and the two figures.

**Why.** The first version is in `report` in `scripts/second_look.py`. It was tested on made-up data with a known answer. It needs clean code, tests and figures.

**Do this**

1. Write `src/hnu/probes.py`: the two probes, and the direction "free minus visited" (difference of means) for each name, two times: from places which are not neighbours (this gives the number) and from neighbours (only shown). See `directions` in `scripts/third_look.py`. Fit on practice maps only, choose the layer on other practice maps.
2. Write in `src/hnu/scores.py`: legal moves, the **four kinds of wrong moves**, both probes in right and wrong moves, and the bootstrap over whole maps.
3. For roads show only the model's own scores. Our probe is weaker there, so it proves nothing.
4. For experiment 2: effect of `exchange` divided by effect of the whole state, and the same for the edit of two other places.
5. Make both figures from made-up data now. Later only the file changes.

**Files:** `src/hnu/probes.py`, `src/hnu/scores.py`, `tests/test_scores.py`, `scripts/make_figures.py`

**Done when**

- [ ] On made-up data with a known answer all numbers come out right, also a "no".
- [ ] A test fails if one map is in the fit and in the test.
- [ ] The kinds of wrong moves add up with the legal moves to 1.
- [ ] One command makes both figures.
- [ ] `uv run hnu check` is green

**Do not:** Writing "the model does not know it". Write "not readable by our probe". Averaging over prompts in place of maps.

**Read first:** [Belinkov (2022)](docs/research/3_probes_and_swaps.md#belinkov), [Hewitt and Liang (2019)](docs/research/3_probes_and_swaps.md#hewitt), [Tang et al. (2026)](docs/research/4_state_and_hybrids.md#tang_et)

<a id="step-04"></a>

### Step 4. Warning and false notes: experiments 3 and 4

| | |
| --- | --- |
| Issue | [#9](https://github.com/hemu77/held-not-used/issues/9) |
| Owner | **Jeffin** |
| Checks the work | Teeyansh |
| Finish by | **Wed 6 Jan** |
| Last safe day | 8 Jan |
| Needs first | [Step 1](#step-01) |
| Opens the door for | [Step 5](#step-05), [Step 6](#step-06) |
| Runs on | laptop CPU |

**In simple words.** Two questions. Can we see a wrong move coming, just before it is written? And what happens inside when another agent tells the model something false?

**Why.** These two are close to other papers. So the simple rival must be strong and the harmless note must be fair.

**Do this**

1. **Warning.** Write the simple signs: the 20 sorted output probabilities, the choice number, the size of the map, roads and free roads at the place. Fit them for each wording alone. Then add the inside and report the gain in AUC.
2. **False notes.** False: "place D was already visited", where D is the free place which the model wants. Harmless: "place D has a market". True: about a place which was really visited. The number is false minus harmless.
3. Count also: is the new move illegal, and does the inside still read D as free?
4. Read the five papers below fully and write in the pull request in three sentences what is still ours.

**Files:** `src/hnu/notes.py`, `tests/test_notes.py`

**Done when**

- [ ] On made-up data where the inside adds nothing, the gain is about 0. Where it adds something, the gain is found.
- [ ] With fewer than 100 wrong moves the code says "too few" and gives no number.
- [ ] False and harmless notes name the same place. A test shows it.
- [ ] `uv run hnu check` is green

**Do not:** Mixing the four wordings in one AUC. Then the probe only reads the wording. Calling it a defence. It is a small test.

**Read first:** [Ni and Zou (2026)](docs/research/6_agent_security.md#ni2026silent), [Sarkar et al. (2026)](docs/research/6_agent_security.md#sarkar2026contextual), [Gong and Zhang (2026)](docs/research/6_agent_security.md#gong2026upstream), [Feng et al. (2025)](docs/research/6_agent_security.md#feng2025propositional), [Kumarappan and Mujoo (2026)](docs/research/6_agent_security.md#kumarappan2026rlhf)

---

## Phase B. Practice on the GPU, then lock

**The GPU comes in here, at step 5.**

<a id="step-05"></a>

### Step 5. Practice run on the GPU

| | |
| --- | --- |
| Issue | [#7](https://github.com/hemu77/held-not-used/issues/7) |
| Owner | **Hemu** |
| Checks the work | Hemu, with the plan reviewer |
| Finish by | **1 to 2 days after you have a GPU** |
| Last safe day | 12 Jan |
| Needs first | [Step 1](#step-01), [Step 2](#step-02), [Step 3](#step-03), [Step 4](#step-04) |
| Opens the door for | [Step 6](#step-06) |
| Runs on | one GPU with 24 GB or more, **8 hours** |

**In simple words.** The full programme one time, on practice maps only. We learn how long it takes, and we fix the layers.

**Why.** Nothing is timed on a GPU. **Without a GPU by 10 January we do not reach ICML.** Then the paper goes to the next venue, and nothing is lost.

**Do this**

1. Get the GPU and write it into `docs/gpu_runbook.md` (no account names). Download the four models at the versions of `configs/models.yaml`.
2. First one map, one model. Look at every number by eye. Then 10 maps. Then all 150.
3. Write `configs/layers.yaml`: for each model the layer of each probe and the layer of experiment 2, by the rule of the plan. Find the layer of experiment 2 on 30 practice maps, not on all 150.
4. Write `scripts/run_main.py`, which does all four experiments for one model and can go on after a stop.
5. Write `docs/practice_run.md`: hours, all numbers, and what surprised you.

**Files:** `scripts/run_main.py`, `configs/layers.yaml`, `docs/practice_run.md`, `docs/gpu_runbook.md`, `runs/registry.csv`

**Done when**

- [ ] All four experiments gave numbers for all four models, or the page says which did not and why.
- [ ] The main run will take under 17 hours, measured.
- [ ] The page compares the numbers with [the first looks](docs/first_looks.md).
- [ ] `uv run hnu check` is green

**Do not:** Trying layers until one looks nice. Calling practice numbers a result.

**Read first:** [Grant et al. (2026)](docs/research/3_probes_and_swaps.md#grant2026divergent)

<a id="step-06"></a>

### Step 6. Lock the rules

| | |
| --- | --- |
| Issue | [#15](https://github.com/hemu77/held-not-used/issues/15) |
| Owner | **Hemu** |
| Checks the work | Teeyansh and Jeffin |
| Finish by | **the day after step 5** |
| Last safe day | 13 Jan |
| Needs first | [Step 1](#step-01), [Step 2](#step-02), [Step 3](#step-03), [Step 4](#step-04), [Step 5](#step-05) |
| Opens the door for | [Step 7](#step-07) |
| Runs on | laptop |

**In simple words.** We lock the plan, the numbers and the code. After this nobody can change a rule by looking at the result.

**Why.** It is the strongest answer to "you chose the rule after you saw the data".

**Do this**

1. All three read `registration/CORE_PLAN.md` one last time. **The professor has said yes to it.**
2. Write `registration/REGISTRATION.md` from it: no names, no university, no repo link.
3. Run `uv run python scripts/freeze.py`. It lists what is missing. Then run it with `--yes` and commit the lock.
4. Upload the text to a registry with a time stamp and an anonymous link, for example OSF. Hemu presses the button.

**Files:** `registration/REGISTRATION.md`, `registration/LOCK.json`

**Done when**

- [ ] `freeze.py` says "Ready" before the lock.
- [ ] The time stamp is earlier than the first sealed run.
- [ ] `uv run hnu check` is green

**Do not:** Locking with an open question.

**Read first:** [van Miltenburg et al. (2021)](docs/research/5_warning_and_statistics.md#miltenburg2021prereg)

---

## Phase C. The real run and the paper

Writing starts on 7 January, before the results.

<a id="step-07"></a>

### Step 7. Main run on the sealed maps

| | |
| --- | --- |
| Issue | [#17](https://github.com/hemu77/held-not-used/issues/17) |
| Owner | **Hemu** |
| Checks the work | Teeyansh |
| Finish by | **1 to 2 days after step 6** |
| Last safe day | 16 Jan |
| Needs first | [Step 6](#step-06) |
| Opens the door for | [Step 8](#step-08) |
| Runs on | GPU, **17 hours** |

**In simple words.** The real exam. The sealed maps open one time, and the four models run exactly as we wrote.

**Why.** All numbers of the paper come from here.

**Do this**

1. Open the maps only with `open_sealed`. Run the smallest model first.
2. Look for crashes only, not for effects, until all four are finished.
3. Before each model: hours used + hours needed must be under 25. If not, stop and decide.
4. Then run the scores and figures one time.

**Files:** `runs/registry.csv`, `paper/figures/`, `paper/tables/`

**Done when**

- [ ] All prompts are counted: done or failed, with a reason.
- [ ] Every run starts from a commit after the lock.
- [ ] One command makes every number and figure again from the saved files.
- [ ] `uv run hnu check` is green

**Do not:** Running again because the number is not nice.

<a id="step-08"></a>

### Step 8. Write, attack and submit

| | |
| --- | --- |
| Issue | [#32](https://github.com/hemu77/held-not-used/issues/32) |
| Owner | **Teeyansh and Jeffin, Hemu leads** |
| Checks the work | all three |
| Finish by | **start on 7 Jan** |
| Last safe day | 21 Jan |
| Needs first | [Step 7](#step-07) |
| Opens the door for | the submission |
| Runs on | laptop. Only the results need step 7. The rest starts now |

**In simple words.** At most eight pages. Method, related work and limits can be written now. Then each of us plays the angry reviewer for a day.

**Why.** Teams which start to write after the results are late.

**Do this**

1. **From 7 January:** Teeyansh writes the method, Jeffin the related work and limits, Hemu the introduction.
2. **By 14 January:** title, abstract and author list on OpenReview. After this day no author can be added. The abstract says only what practice maps allow.
3. After step 7: results. Use only the words allowed in the plan.
4. One of us opens every paper which we cite.
5. Each of us writes the three strongest reasons to reject. Fix or answer them.
6. Make the anonymous code package, go through `docs/submission_checklist.md`, submit on 21 January.
7. **If it is not complete on 21 January, we do not submit.** It goes to the next venue (D-044).

**Files:** `paper/sections/`, `paper/refs.bib`, `docs/submission_checklist.md`

**Done when**

- [ ] At most 8 pages in the official style.
- [ ] No name, university or repo link in the text.
- [ ] A "no" and a "not clear" are shown at the same size as a "yes".
- [ ] A friend who does not know the project explains figure 1 correctly.
- [ ] `uv run hnu check` is green

**Do not:** Writing "first", "novel" or "proves".

**Read first:** [Ni and Zou (2026)](docs/research/6_agent_security.md#ni2026silent), [Sclar et al. (2024)](docs/research/3_probes_and_swaps.md#sclar2024format), [Yang et al. (2026)](docs/research/1_held_or_used.md#yang2026lexical), [Luo et al. (2026)](docs/research/1_held_or_used.md#luo)
