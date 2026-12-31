# Notes for the hook engine (step 03)

On 30 December 2026 we tried step 03 one time in a throwaway copy, with **tiny random models** on a CPU. It worked for both families. No real weights and no GPU were tested. These notes save you a day.

## What works

- torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, Python 3.12 and 3.13. They are pinned in `pyproject.toml`: `uv sync --extra cpu` or `uv sync --extra gpu`. `nnsight` is not needed.
- Classes: `Qwen3_5ForCausalLM` with `Qwen3_5TextConfig`, and `Gemma4ForCausalLM` with `Gemma4TextConfig`.
- Hook place for both: a forward hook on the **output** of `model.model.layers[L]`. It is one plain tensor. Read and edit `[:, -1]`.
- An empty edit gave identical scores. torch agreed with `swap.py` within 1e-5. Cached and full runs agreed within 2.2e-6 in float32.

## Ten traps

| Trap | Fix |
| --- | --- |
| `Gemma4ForCausalLM.from_pretrained(repo)` can leave **random weights** and only prints a warning | Pass `key_mapping={r"^model\.language_model\.": "model."}`. Stop if the list of missing keys is not empty |
| Reasoning is on by default in Qwen3.5-4B and off in 2B | Always pass `enable_thinking=False` |
| In bfloat16 a score of 20.06 becomes 20.0, so q can jump by about 0.03 | Calculate the scores of the names in float32 from the last hidden state. Keep Gemma's soft cap |
| A cache changes when it is used, and `crop` fails | `deepcopy` the cache for each edit |
| Right padding gives wrong scores | Left padding and an attention mask |
| `output_hidden_states` does not show the edit | Read with your own hook |
| Later Gemma layers see only one token with `logits_to_keep=1` | Use the index -1, never a counted position |
| Tiny random Qwen layers forget after about 8 tokens | In tests, the two texts must differ near the end |
| Test time jumps between 7 and 142 seconds | Set `OMP_NUM_THREADS=1` |
| Qwen says it is "much slower" without `flash-linear-attention` | Decide before the timing in step 08, and write it down |

## Tests and CI

- Mark the tests with `@pytest.mark.torch`, and import torch inside the tests. Then people without torch are not disturbed. `skip` is forbidden here.
- At the end of the `tests` job in `.github/workflows/ci.yml` add:

```yaml
      - run: uv sync --locked --extra cpu
      - run: uv run pytest tests/test_hooks.py -m torch
```
