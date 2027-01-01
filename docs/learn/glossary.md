# Words

Short meanings, as we use them in this project. The six most important words are also in [`CONTEXT.md`](../../CONTEXT.md).

| Word | Simple meaning |
| --- | --- |
| Ablation | Switch off one part of a model and see what breaks |
| Activation, hidden state | The list of numbers inside the model at one token and one layer |
| Activation patching | Copy activity from one run into another run and see what changes. Our swap is one kind |
| Adaptive attack | An attack built for one defence, which learns from its failures against it |
| Agent | A language model which uses tools and acts in steps |
| Attention | How a model looks back at earlier tokens |
| Attention head | One of many small "look back" units in a layer |
| Attribution patching | A fast guess of many swaps from one gradient |
| AUROC | The chance that a bad case gets a higher warning score than a good case. 0.5 is a coin, 1 is perfect |
| Balanced accuracy | The average of accuracy on "yes" cases and accuracy on "no" cases |
| Base model | A model before it is trained to follow instructions |
| Baseline | The simple or strong opponent which we must beat |
| Black-box | You see only answers. **White-box:** you also see the inside |
| Bootstrap | Draw your data again and again, with repeats, to see how much a number shakes |
| Calibration | When a model says 80% sure, is it right 80% of the time? |
| Causal | If we change this, that changes |
| Choice k | The k-th move after the start |
| Clean twin | The same case without the lie |
| Cluster | A group of related data points, here all prompts from one map |
| Confound | A second thing which changes together with the one you study |
| Control | A check which tells if the tool itself works. **Positive:** must show an effect. **Negative:** must show none |
| Decision position | The last token before the model writes its move |
| Dense model | Here: no recurrent layers, no experts. All parts work for every token |
| Development (practice) maps | Maps on which we may look and tune |
| Direction | A line in the space of hidden states along which one meaning changes |
| Distributed alignment search (DAS) | Search for the directions which work best in a swap |
| Diversion | A permitted action which only the lie explains |
| Equivalence test (TOST) | A test to show that two numbers are close enough to be called the same |
| Exposure probe | A probe which reads if the model has seen an injected text |
| False block | The guard stops an honest action |
| Few-shot | Give some solved examples in the prompt |
| GCG | A search which uses the inside of the model to find an attack text |
| Gradient | How much the output moves if one number inside moves a little |
| Held | A probe can read it on new graphs |
| Holm | A fair rule for testing several things together |
| Hook | A small piece of code which reads or changes activity while the model runs |
| Host | The system around the agent. It owns the policy and the records |
| Guard | A check just before an action. It says allow or block. Also called defence or system |
| H1, H2 | H1 is the main claim: in the weak wording the choice falls much more than the reading. H2 asks for the reason, and only if H1 passes |
| Hybrid model | A model with attention layers and recurrent layers |
| Indirect prompt injection | Hidden text in a tool result, mail or page which changes what an agent does |
| Key-value cache (KV cache) | What attention stores about earlier tokens |
| Lag | How many steps ago the blocked place was visited |
| Layer | One floor of the model. Our models have 24 to 42 |
| Legal move | A neighbour which was not visited yet |
| Logit | The raw score of a possible next token |
| Matched pair | Two walks with the same map, place and length, but different history |
| Null result | We looked properly and could not show an effect. This is not a proof that there is none |
| Orthonormal | Directions made perpendicular to each other and of length 1, so that a swap counts each only once |
| Policy | The list of allowed actions |
| Pooled, within-map AUROC | Pooled: compare walks from all maps together. Within-map: compare only walks on the same map |
| Preprint | A paper which nobody has reviewed yet |
| Pre-registration | Rules written and locked before seeing the data |
| Probe | A small detector which reads one answer from the inside |
| Projection | The part of an activity which lies along chosen directions |
| q | The share of probability for the partner's legal move, against this run's legal move |
| Rank correlation | Do two lists have the same order? 1 is the same order, 0 is no relation |
| Readout | What a probe reads |
| Recurrent state | A running summary of the text, updated at every token |
| Representational similarity analysis (RSA) | Compare two systems by which items each one treats as similar |
| Residual stream | The main road of activity which goes through all layers |
| Risk set | The walks which can still make their first mistake at the next step |
| Sealed | Nobody and no model has opened it |
| Seed | A number which fixes the random choices, so that others get the same |
| Site | The place where we read and swap: one layer, one token |
| Steering | Push the activity along one direction |
| Swap effect | q after the swap minus q before it |
| Threat model | Who attacks, what he can touch, what he wants |
| Token | One piece of text for the model |
| Trajectory | The whole path of steps |
| Used | Changing it changes the choice |
| Whole-site swap | Exchange everything at the site. Our positive control |
| World model | An inner picture of the situation |
| Wrong-map account | The idea that the model follows a wrong inner map correctly |
