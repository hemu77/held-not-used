# Your first 30 minutes

Follow the steps in order. You need a computer with internet. You do **not** need a GPU, and you do not need to know git well.

Commands are for Windows (PowerShell) and for Mac or Linux. If only one is written, it is the same on both.

## 1. Accept the invite (2 minutes)

The repo is public, so you can read and clone it at once. To **push** your work you need an invite from Hemu. Open it from your email or from <https://github.com/notifications>. If you are not invited yet, go on with steps 2 to 4 and the reading.

## 2. Install two programs (5 minutes)

| | Windows | Mac | Linux |
| --- | --- | --- | --- |
| git | `winget install Git.Git` | `xcode-select --install` | `sudo apt install git` |
| uv (brings the right Python) | `winget install astral-sh.uv` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` | same as Mac |

**Close the terminal and open a new one.** Then tell git who you are:

```text
git config --global user.name "Your Name"
git config --global user.email "the email of your GitHub account"
```

To hide your email, use the "noreply" address from GitHub, Settings, Emails.

## 3. Get the code (3 minutes)

```text
git clone https://github.com/hemu77/held-not-used
cd held-not-used
uv sync
uv run pre-commit install
```

On Windows, the first `git clone` opens a browser and asks you to sign in to GitHub. On Mac or Linux, first install the [GitHub CLI](https://cli.github.com), run `gh auth login`, choose GitHub.com, HTTPS and the browser, and say yes to "Authenticate Git". Your GitHub password does not work in the terminal.

## 4. See that it works (3 minutes)

```text
uv run hnu doctor
uv run hnu demo
uv run hnu check
```

- `doctor` looks at your computer and tells how to fix what is missing.
- `demo` shows the idea of the paper on a small toy.
- `check` runs all tests, the same as GitHub does.

No computer free? On the GitHub page press **Code, Codespaces, Create codespace**. The same commands work there in the browser.

## 5. Your first change (10 minutes)

Six words first. **Branch:** your own copy of the work. **Commit:** a saved step with a message. **Push:** send your commits to GitHub. **Pull request:** ask to put your branch into `main`. **Merge:** it goes in. **Squash:** all your commits become one.

Fill your own row in the table ["Say hello"](TEAM.md#say-hello) of `TEAM.md`. It is small on purpose: you learn the full path once, and after that every change is the same.

```text
git switch -c hello-yourname
```

Write your own name in place of `yourname`. Open `docs/TEAM.md`, fill your row, save. Then:

```text
uv run hnu check
git add docs/TEAM.md
git commit -m "Add my row to the team page"
git push -u origin hello-yourname
```

Git prints a link. Open it, press **Create pull request**, and fill the form:

1. Delete `Closes #` and write `No issue: my first change` in its place.
2. Tick all boxes under "Before you ask for a review", also those which do not apply.
3. After "AI help" write what an AI did, or `nothing`.
4. Leave "For the reviewer" empty.

Wait for the green tick. Then Hemu merges it.

## 6. Take real work

1. Read [the learning pages](learn/README.md), about one hour.
2. Take your step from [`TICKETS.md`](../TICKETS.md). They are in order.
3. Write a comment on the issue, or open a "Piece of work" issue if there is none.

## Every day after that

```text
git switch main
git pull
git switch -c short-name-of-the-work
```

Work, run `uv run hnu check`, commit, push, open a pull request. One branch for one job.

## When something breaks

| You see | Why | Do this |
| --- | --- | --- |
| `uv` is not recognized, or command not found | The terminal is old | Close it and open a new one |
| `Repository not found` on clone | A typing mistake in the address | Copy the command from step 3 again |
| `running scripts is disabled` on Windows | PowerShell blocks scripts | You do not need to activate anything. Always write `uv run` before the command |
| `Please tell me who you are` | Step 2 is missing | Run the two `git config` lines |
| `Permission denied` or `403` on push | No write access | Ask Hemu to check your invite |
| The commit is stopped and files changed | The pre-commit check repaired the style | Run `git add` and `git commit` again |
| `format` or `lint` says FIX | Style | `uv run ruff format`, then `uv run ruff check --fix` |
| `library` says a file is old | You changed `papers.json` or a page | `uv run python scripts/build_library.py` |
| `agents` says not up to date | You changed `.claude/agents` | `uv run python scripts/sync_agents.py` |
| `rejected ... fetch first` on push | Somebody pushed before you | `git pull --rebase`, then push again |
| `CONFLICT` | Two people changed the same line | Open the file, keep the right lines, remove the `<<<<` marks, `git add` it, then `git rebase --continue`. Not sure? `git rebase --abort` and ask |
| I committed on `main` by mistake | It happens | `git switch -c new-branch` keeps your work there. Then `git branch -f main origin/main` repairs your `main`. Push the branch, not `main` |
| On GitHub every check is red after a few seconds, and the page says "The job was not started" | GitHub billing of the repo owner, not your code | Run `uv run hnu check` on your computer, write "green on my computer" in the pull request, and tell Hemu |
| Certificate error in the university network | A proxy | Try another network once. If it still fails, open an issue |

**Stuck for more than 30 minutes?** Open an issue with the "Question or idea" form. Write what you typed and what you saw. A question which is asked once and answered in [Questions people ask](learn/4_questions.md) helps everybody.
