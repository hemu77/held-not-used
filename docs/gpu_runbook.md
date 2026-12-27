# GPU runbook (Hemu only)

H-01 and H-04 fill the blanks. Never write a real account name or a token here.

## One job

```bash
sbatch --export=ALL,TICKET=H-06,CMD="uv run python -m hnu.<module> ..." slurm/run.sbatch
```

The script stops if the code is not committed. That is on purpose.

## Cards

| Site | Card | Partition | Longest job | Usual wait | Tested on |
| --- | --- | --- | --- | --- | --- |
| Hoffman2 | A100 | ? | ? | ? | ? |
| Hoffman2 | H100 | ? | ? | ? | ? |
| Hoffman2 | H200 (only for Qwen4) | ? | ? | ? | ? |
| UA Puma | V100S | ? | ? | ? | probes and statistics only |

## Hours, from the plan

| Ticket | Work | Planned | Measured in pilot | Really used |
| --- | --- | --- | --- | --- |
| H-04, H-05 | Setup, timing, layer checks | 27 | | |
| H-06 | Four main models | 17 | | |
| H-07 | Olmo pair | 9 | | |
| H-08 | Warning walks | 12 | | |
| H-09 | Security cases, guards, black-box attacks | 77 | | |
| H-10 | White-box and AgentDojo | 79 | | |
| H-11 | Box puzzle, Qwen4, reasoning, timeline | 25 | | |
| | **Total** | **246** | | |

After each run add one line to `runs/registry.csv` and copy the output to CyVerse with its SHA-256.
