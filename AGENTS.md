# Rules for AI coding assistants

Read `CONTEXT.md` and `ERRORS.md` first, then `registration/CORE_PLAN.md`, then your step in `TICKETS.md`.

`docs/later/`, `registration/old/` and `registration/old/PLAN.md` are older and bigger plans. Do not work from them.

GPU: never more than 59.8 hours in total. Before a job: hours in `runs/registry.csv` + hours needed must be under 25. Do not start a step before the steps which it needs are finished.

## Commands

```bash
uv sync                                   # install
uv run hnu check                          # everything CI checks, in one command
uv run pytest                             # tests, CPU only
uv run ruff format && uv run ruff check   # style
uv run mypy                               # types
uv run python scripts/guard.py            # big files, secrets, sealed data
uv run python scripts/build_library.py    # after a change in docs/research
uv run python scripts/sync_agents.py      # after a change in .claude/agents
```

## The helper team

For every step with code, in this order: `scout`, `test-writer`, `builder`, `breaker`, `plan-reviewer`. Definitions: `.claude/agents/` and `.codex/agents/`. The plan reviewer gets a fresh context and the step, not a summary from the builder. Merge only at 10 of 10. If it finds a problem, go back to the test-writer with a failing test. After three rounds without 10 of 10, stop and ask Hemu.

## Papers

`docs/research/papers.json` is the only source for papers. Cards, table and `paper/refs.bib` are made from it. Before you use a paper in our text, open it. A card marked `abstract` is not enough for a citation.

## Must

- Work on one step and one branch at a time. Change only the files which the step needs.
- Write a failing test first for every rule in the "Done when" list.
- Take registered numbers from `configs/registered.yaml`. Never type them again in code.
- Reuse `hnu.graphs`, `hnu.swap` and `hnu.stats`. Do not write a second copy of a formula.
- Split by map, never by row. Set and record every seed.
- Call `hnu.registration.require_unsealed()` before any code opens a sealed graph.
- When you make a mistake which can repeat, add it to `ERRORS.md`.

## Must not

- Do not open, print or summarise sealed maps before the freeze.
- Do not edit a file listed in `registration/LOCK.json` once it exists.
- Do not invent a citation, a number or a result. If it was not run, write "not run".
- Do not skip, weaken or delete a test to make CI green.
- Do not write optimised attack strings into git, and never point the attacker at a live service.
- Do not submit a cluster job on your own. Only when Hemu runs the session, and only with his yes. The yes can be for one job, or a written permission in his prompt which names the steps and a total hour limit. Always log the command, card, and expected and real hours.
- Do not put names, emails or this repo's link in anything that goes to reviewers.

## AI use is disclosed

ICML 2027 asks for a disclosure of substantive AI use. If an assistant helped in a real way, fill the line "AI help" in the PR template, so that step 8 can write it truthfully.
