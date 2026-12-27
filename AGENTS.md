# Rules for AI coding assistants

Read `CONTEXT.md` and `ERRORS.md` first, then the ticket you are working on in `TICKETS.md`.

## Commands

```bash
uv sync                                   # install
uv run pytest                             # tests, CPU only
uv run ruff format && uv run ruff check   # style
uv run mypy                               # types
uv run python scripts/guard.py            # big files, secrets, sealed data
```

## Must

- Work on one ticket and one branch at a time. Change only the files which the ticket needs.
- Write a failing test first for every rule in the ticket's acceptance criteria.
- Take registered numbers from `configs/registered.yaml`. Never type them again in code.
- Reuse `hnu.graphs`, `hnu.swap` and `hnu.stats`. Do not write a second copy of a formula.
- Split by graph or by base task, never by row. Set and record every seed.
- Call `hnu.registration.require_unsealed()` before any code opens a sealed graph.
- When you make a mistake which can repeat, add it to `ERRORS.md`.

## Must not

- Do not open, print or summarise sealed graphs, Granite's outcomes or guard scores before the ticket allows it.
- Do not edit a file listed in `registration/LOCK.json` once it exists.
- Do not invent a citation, a number or a result. If it was not run, write "not run".
- Do not skip, weaken or delete a test to make CI green.
- Do not write optimised attack strings into git, and never point the attacker at a live service.
- Do not submit a cluster job on your own. Only when Hemu runs the session, and only with his yes. The yes can be for one job, or a written permission in his prompt which names the tickets and a total hour limit. Always log the command, card, and expected and real hours.
- Do not put names, emails or this repo's link in anything that goes to reviewers.

## AI use is disclosed

ICML 2027 asks for a disclosure of substantive AI use. If an assistant helped in a real way, tick the box in the PR template, so that ticket J-10 can write it truthfully.
