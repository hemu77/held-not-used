# Work on a step with Codex or Claude Code

Copy this, change the number, and paste it.

```text
Work on step NN of this repo. Do only this step.

1. git switch main, git pull, make a branch step-NN.
2. Read AGENTS.md, CONTEXT.md, ERRORS.md, step NN in TICKETS.md, and registration/CORE_PLAN.md fully.
3. Use the helper team in this order, each with a fresh context: scout, test-writer, builder,
   breaker, plan-reviewer. They are in .codex/agents and .claude/agents.
4. The plan-reviewer scores the change out of 10 with proof. Below 10: go back to a failing test.
   After three rounds without 10, stop and show me the open points.
5. uv run hnu check must be green.
6. Open a pull request with the form. Write the proof next to every "Done when" box.
   Do not merge it.

Stop and ask me if: the step and the core plan disagree, a needed step is not finished,
something costs money, or a rule would have to change.
Never open sealed maps. Never call a pilot or toy number a result.
```

**For a GPU step (08, 09, 11, 12)** add these lines, filled by Hemu. Never commit them:

```text
Machine and login: ...
Folder for models and outputs: ...
Hours allowed in this session: ...   Hours used so far: ...
You may start jobs for this step only, inside these hours. Log every job in runs/registry.csv.
If hours used + hours needed is more than 31, stop.
```

Good order for Hemu: step 03 now, step 07 when a GPU is there, then 08 and 09.
