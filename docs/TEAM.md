# Team

| Person | GitHub | Role | Backup |
| --- | --- | --- | --- |
| Hemu | `hemu77` | Lead, model surgery, all GPU runs, submission | Teeyansh for writing, nobody for GPU |
| Teeyansh | see "Say hello" below | Maps, probes, statistics, Tests 1 and 2 | Jeffin |
| Jeffin | see "Say hello" below | Security, Test 3 | Teeyansh |

## Say hello

This is your first pull request. Fill your own row. See [`ONBOARDING.md`](ONBOARDING.md#5-your-first-change-10-minutes).

| Name | GitHub | I want to work on | I want to learn | Best time to reach me |
| --- | --- | --- | --- | --- |
| Hemu | `hemu77` | Model surgery, Test 1 | | |
| Teeyansh | | | | |
| Jeffin | | | | |

## Things to know

Only Hemu can get GPU access, and it is on hold now. That is our biggest single risk. So every GPU script must be started by one command written in `docs/gpu_runbook.md`, and jobs must save checkpoints.

Teeyansh and Jeffin do not review their own tickets. Hemu does review his own, so his PRs must show proof for each acceptance box: a test name, a log line or a table.
