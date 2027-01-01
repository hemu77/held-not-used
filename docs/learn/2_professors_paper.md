# The professor's paper: where our idea comes from

**Paper:** *Lost in the Movement: Why LLMs Represent the Graph Structure They Fail to Navigate*. Dalal Alharthi, University of Arizona.

**Please read this first**

- The paper is **not published**. Do not share the manuscript, and do not copy its text or tables. In our paper we cite it as an unpublished manuscript.
- These are our own notes, made in September 2026 from the full 10-page manuscript. We do not have the paper's code or prompts yet. The manuscript is not in this repo. You do not need it to read this page. Before any number below goes into our paper, check it against the manuscript, which Hemu shares on request.

## The question, in one picture

You know the way to a friend's house. You could draw the map. But while driving and talking, you take a wrong turn. The map was fine. The **driving** went wrong.

The paper asks if language models fail in the same way. It gives two names:

- **Map:** the model's inside knowledge of how places are connected.
- **Control:** picking the correct next move at each step, using where you are and where you have been.

Its answer: in two small models, the map stays and the control fails.

## What was done

**The task.** The model gets a small graph in words, a start and a goal. At each step it writes a **scratchpad**: current place, visited places, possible next places, and its choice. A program checks each move. The first wrong move is the "first behavioural error".

| Graph type | Size | Why it is there |
| --- | --- | --- |
| Line | 5 or 10 places | Almost nothing to remember |
| Tree | 7 or 15 places | You must remember which branches are done |
| Clustered | 8 or 12 places | Many short paths, so many choices |

**The models.** Phi-3 Mini (3.8B, 32 layers) and Gemma (2B, 18 layers). They are small on purpose: the method needs to see every layer at every step, and closed models do not allow that.

**The size.** 240 main trials: 40 graph tasks, 2 models, 3 ways of prompting. There were extra trials for comparing prompts.

## What was found

### 1. The models start well and do not finish

- The first three moves were all valid in **55% to 75%** of trials, depending on the prompt.
- Complete correct paths were almost zero on graphs with 7 or more places.

### 2. The map can be read from inside

- **Map similarity.** Take the hidden state at each step and compare all steps with each other. Are steps at nearby places also similar inside? The rank correlation with real graph distance was about **0.60** (95% interval 0.52 to 0.68). This method is called representational similarity analysis, or RSA.
- **Probes.** Small detectors trained on the hidden state could answer questions about the graph:

| Question to the probe | Correct |
| --- | --- |
| Are these two places connected? | 89.2% |
| Is this place on the correct path? | 84.7% |
| Are they two hops apart? | 81.3% |
| How near is the goal? | 79.8% |
| Same branch of the tree? | 76.3% |
| Are they three hops apart? | 71.2% |

### 3. The model stops looking at its own notes

Attention weights show where the model looks. They do not prove that it uses what it looks at. At step 1, about 60% to 70% of attention was on the useful state words (current place, visited, options). By step 6 it was 35% to 45%. Attention moved to the text which the model itself had just written.

### 4. Three interventions

This part is important for us. The paper did not only look. It also changed things inside.

| What was changed | Result | What it tells |
| --- | --- | --- |
| **Attention patching.** Copy the attention pattern of the good early steps into the bad later steps of the same trial | Valid moves went from 21% to 47%. With a pattern from another graph, only 21% to 22% | The useful signal is specific to that trial |
| **Switching off heads.** Remove the 5% of attention heads which look most at state words | Valid moves fell from 78% to 31%. Random heads: 74% to 71% | Those heads matter. But a probe for the visited list also fell, from 83% to 56% |
| **Pushing a direction.** Add more of the "this place is on the path" direction | Valid moves rose by about 12 points (plus or minus 4) | A small gain. The information was mostly there already |

### 5. Good judges, poor drivers

When the same models only had to **choose** among ready paths made by a normal graph program, they were right in 50% (line) to 100% (tree) of cases, and they rejected 92% of the invalid paths.

### 6. How they fail

45% of failures were a wrong record of the state. 32% were roads which do not exist.

### 7. A warning before the mistake

In 78% of cases the attention drifted before the first mistake was visible. With a random reference state this was about 51%, so chance. After simple controls (length, token count, format mistakes, entropy) the drift added about 0.14 to the AUC of an error predictor. This is a correlation. It is the forerunner of a warning test which we keep for a later paper. We still cite it.

## What the paper itself says it does not claim

- Not all models, and not large models. Only two small ones, on made-up graphs.
- Not one single "control mechanism".
- Nothing about deployed or safety-critical systems.
- The drift signals are correlations. Causal words are only for the three interventions.

We should be equally careful.

## What stays open, and what we do about it

| Open point | Why it is open | What our paper does |
| --- | --- | --- |
| Are map and control really separate? | Switching off the "control" heads also damaged what the probe could read about visited places | We do not switch anything off. We **replace** only the part which says what is legal, with the same part from a matched walk |
| Is the *content* used, or only the attention pattern? | Attention patching moves where the model looks, not what it knows | We change the content (which move is legal) and see if the choice follows |
| Does use fall with walk length, or is it only older memory? | Later steps are also later in the text, and visited places are further back | We show early and late choices with the **same** number of steps since the blocked place was visited, without a claim. Our first look did not find a fall, but with other models and another prompt style than hers |
| Is the map itself wrong in the failed cases? | A wrong map with correct driving looks the same from outside | We test this on the same graphs |
| Is it because of attention? | Both models are attention-only | Not in this paper. Two of our four models also carry a running memory, but we do not test the reason |
| Can we warn early? | Her signal comes before the visible mistake, but is not tested one full move ahead against a strong baseline, or on a new model family | Not in this paper, kept for later |
| Can it help security? | Outside the paper's aim | Not in this paper, kept for later |

## How to speak about her paper

**Say:** "Alharthi (unpublished) reports that graph structure stays readable in two small models while their navigation fails, and gives three interventions which point to control. We ask a narrower question: when we change *which move is legal* inside the model, does the choice follow, and does that change along the walk?"

**Do not say:**

- "She only showed correlation." She ran three interventions.
- "She proved that the map and the control are separate." The head result does not allow that, and the paper reports it openly.
- "We are the first to show that models know but do not act." Many papers show this. See [the research library](../research/README.md).

## A correction in our own plan

Our plan of 9 December and our video say "probe correlation 0.50 to 0.70". That is the **map similarity** score (RSA), not a probe score. The probes were 71% to 89% correct. Our plan also does not mention her three interventions. Both points must be fixed before the paper goes out. They are logged as E-008 in [`ERRORS.md`](../../ERRORS.md) and D-012 in [`DECISIONS.md`](../DECISIONS.md).

## Questions to ask the professor

1. May we have the final version, the prompts and the code?
2. What is the publication status, and how does she want to be cited?
3. In the head experiment, was the probe trained again after the heads were removed, or was the old probe used? The answer changes what 83% to 56% means.
4. Did accuracy change with the distance to the visited place, and not only with the step number?
5. Is she an author of our paper? ICML does not allow adding authors after 14 January.
