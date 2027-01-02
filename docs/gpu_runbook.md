# GPU runbook (Hemu)

**Never more than 59.8 GPU-hours.** 25 are planned. The other 34.8 only after a written yes from Hemu in the issue.

## Before every run

1. Add up the hours in `runs/registry.csv`.
2. Hours used + hours needed must be under 25. If not, stop.
3. Everything is committed. The start script refuses if not.
4. The run can continue after a stop.
5. `uv sync --extra gpu` is done on this machine.

## Hours

| Step | Work | Planned | Measured in step 5 | Really used |
| --- | --- | --- | --- | --- |
| 5 | Practice run: four models, layers, timing | 8 | | |
| 7 | Main run: four models, four experiments | 17 | | |
| | **Planned** | **25** | | |
| | Reserve | 34.8 | | |

`uv run hnu check` turns red if the registry goes over 59.8.

## Which card

| Model | Weights | Fits on the 8 GB laptop card? |
| --- | --- | --- |
| Qwen3.5-2B | 4.6 GB | By size yes, one prompt at a time. Not tested |
| Qwen3.5-4B | 9.3 GB | No |
| Gemma 4 E2B | 10.3 GB | No |
| Gemma 4 E4B | 16.0 GB | No |

By size, one card with 24 GB should be enough for all four, one after another. Not tested. Laptop hours are written in the registry too.

## Machines (step 5 fills this, no account names)

| Place | Card and memory | Longest job | Tested on |
| --- | --- | --- | --- |
| ? | ? | ? | ? |

## Start a job

With Slurm:

```bash
sbatch --export=ALL,TICKET=step-5,CMD="uv run python scripts/run_main.py" slurm/run.sbatch
```

Without Slurm, on a rented machine: run the same `uv run ...` command directly. The code does not care where it runs.

After each run: one line in `runs/registry.csv`, and copy the output with its SHA-256 to a safe place outside git.
