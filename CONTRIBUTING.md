# How we work

New here? Do [`docs/ONBOARDING.md`](docs/ONBOARDING.md) first.

## One change, from start to end

1. **Pick.** Take an issue. Write a comment: "I take this". Take the steps of [`TICKETS.md`](TICKETS.md) in order. Do not start one before the steps which it needs are finished.
2. **Branch.** `git switch main`, `git pull`, `git switch -c short-name`.
3. **Test first.** For a new rule, write a test which fails. Then write the code.
4. **Check.** `uv run hnu check` must be green. It runs the same checks as GitHub.
5. **Pull request.** Open it early as a draft. Fill the form in simple words.
6. **Review.** The reviewer runs the code. He does not only read it.
7. **Merge.** Squash, when everything is green and every box is ticked.

Small and often is better than big and late. A pull request which needs more than 20 minutes to read is too big.

## Who reviews

- Teeyansh and Jeffin: another person reviews, within 24 hours.
- Hemu: no outside reviewer. He runs the plan reviewer below and writes the proof for each box.

## What GitHub checks

| Check | What it looks at | If it is red |
| --- | --- | --- |
| `quality` | Style, types, links, citations, the library, names in the paper, sealed data, secrets | `uv run hnu check` shows the same message |
| `tests` | All tests, on Linux with Python 3.12 and 3.13, and on Windows. At least 85% of the code must be tested | `uv run pytest` |
| `paper` | The PDF builds, no missing citation, and every reference works. It does this only if `paper/` changed | Read the last lines of the log |
| `all-green` | Everything above passed | Fix the red one |
| `pr-text` | The form is filled: an issue number, or "No issue: why", and all boxes ticked | Edit the text of the pull request. It runs again by itself |

Never make a check green by switching off a test. If a check is wrong, open an issue.

## The AI helpers

You may work alone, or with the helper team in `.claude/agents` (for Claude Code) and `.codex/agents` (for Codex). The order is always:

| Step | Helper | Job |
| --- | --- | --- |
| 1 | `scout` | Reads the step, the plan and the code. Finds the rules and the traps. Changes nothing |
| 2 | `test-writer` | Writes tests which fail |
| 3 | `builder` | Writes the smallest code which passes them |
| 4 | `breaker` | Tries to break it with strange inputs |
| 5 | `plan-reviewer` | Compares everything with the research plan. Ten points, with proof. Merge only at 10 of 10 |

Example: "Use the scout on step 01. Then the test-writer. Stop there and show me."

Change a helper only in `.claude/agents`, then run `uv run python scripts/sync_agents.py`.

A helper can be wrong. You are responsible for what you merge. Say in the pull request what the AI did.

## Need a GPU?

Only Hemu runs GPU jobs, and only in steps 07, 08, 09, 11 and 12. The limit is 59.8 hours for the whole paper. First make the script work on a CPU with a tiny model. Then open a "GPU request" with the exact command and the hours.

## Data and secrets

- Git keeps code, configs, small tables and hashes. Big files stay outside, with a SHA-256.
- Never commit: tokens, sealed maps, texts made by an attacker program, or a cluster account name.
- No names, emails or repo link in anything which goes to reviewers.

## Stuck?

After 30 minutes, open an issue with the "Question or idea" form. Asking early is part of the job.
