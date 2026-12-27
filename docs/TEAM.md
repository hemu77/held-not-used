# Team

| Person | GitHub | Role | Backup |
| --- | --- | --- | --- |
| Hemu | `hemu77` | Lead, model surgery, all GPU runs, submission | Teeyansh for writing, nobody for GPU |
| Teeyansh | to be filled in H-01 | Maps, probes, statistics, Tests 1 and 2 | Jeffin |
| Jeffin | to be filled in H-01 | Security, Test 3 | Teeyansh |

Hemu is the only person with GPU access. That is our biggest single risk. So every GPU script must be started by one command written in `docs/gpu_runbook.md`, and jobs must save checkpoints.

Teeyansh and Jeffin do not review their own tickets. Hemu does review his own, so his PRs must show proof for each acceptance box: a test name, a log line or a table.
