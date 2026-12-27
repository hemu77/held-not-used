# How we work

1. Pick your next ticket from `TICKETS.md`. Assign the GitHub issue to yourself.
2. Make a branch with the name given in the ticket.
3. Commit small and often. Push every evening, also when it is not finished, as a draft PR.
4. Open the PR, write `Closes #<issue>`, and copy the ticket's acceptance criteria into it.
5. For Teeyansh and Jeffin: your reviewer answers within 24 hours. He must run the code, not only read it.
6. For Hemu: no outside reviewer. He writes the proof for each acceptance box in the PR and merges it himself.
7. Merge with squash when CI is green and every box is ticked.

**Daily, 9 pm Arizona time:** three lines from each person in the team chat. Done today, doing tomorrow, stuck on.

**Stuck for more than 2 hours?** Say it. Our calendar has no space for silent problems.

**Need a GPU?** Make the script run on CPU with a tiny model first, write the exact command and expected hours in the issue, add the label `needs-gpu` and tag Hemu.

**Data:** big files go to CyVerse with a SHA-256 hash. Git keeps only code, configs, small tables and hashes.

**Never commit:** tokens, sealed graphs, raw attack text, or anything with a cluster account name.
