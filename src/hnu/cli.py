"""Small commands for people: `hnu demo`, `hnu doctor` and `hnu check`. Plain ASCII output."""

from __future__ import annotations

import argparse
import io
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from hnu.graphs import Graph, legal_moves, matched_pairs
from hnu.toy import ToyWalker

EXAMPLE_ROADS = ("AB", "AD", "BC", "DC", "BG", "DG")


def example_map() -> Graph:
    return Graph.from_edges((road[0], road[1]) for road in EXAMPLE_ROADS)


def demo() -> int:
    graph = example_map()
    pair = next(p for p in matched_pairs(graph, "A", 3) if p.walk_a[-1] == "C")
    print("THE MAP (G is the goal)\n")
    print("      B")
    print("    / | \\")
    print("   A  C  G")
    print("    \\ | /")
    print("      D\n")
    print("THE RULE: move to a neighbour you have not visited yet.\n")
    for walk in (pair.walk_a, pair.walk_b):
        print(f"  Walk {' > '.join(walk)}   legal next move: {', '.join(legal_moves(graph, walk))}")
    print("\nSame map, same place, same number of steps. Only the history is different.")
    print("\nTHE SWAP: into walk A > B > C we paste the 'which move is legal' part of A > D > C.")
    print("Then we ask: does the choice move from D towards B?\n")
    toys = {
        "Toy 1, holds the rules and uses them": ToyWalker(use_early=1.0),
        "Toy 2, holds the rules, does not use them": ToyWalker(use_early=0.0),
    }
    for name, toy in toys.items():
        inside = toy.hidden(graph, pair.walk_a)
        says = "D" if toy.read(inside, "D") > 0 > toy.read(inside, "B") else "something else"
        before, after = toy.swap(graph, pair.walk_a, pair.walk_b, d="B", r="D")
        print(f"  {name}")
        print(f"    a probe reads inside it: legal move is {says}")
        print(f"    share for B against D:   {before:.2f} before, {after:.2f} after the swap\n")
    print("Both toys hold the answer. Only toy 1 acts on it. Toy 2 is 'held, not used'.")
    print("The paper asks which of the two a real model is, when it chooses a wrong place.")
    print("\nThis is a toy. We planted this behaviour, so it proves nothing about real models.")
    return 0


def _run(*command: str) -> str | None:
    """Output of a command, or None if the program is missing or fails."""
    if shutil.which(command[0]) is None:
        return None
    done = subprocess.run(
        command, capture_output=True, encoding="utf-8", errors="replace", check=False
    )
    return done.stdout.strip() if done.returncode == 0 else None


def doctor() -> int:
    problems = 0

    def line(ok: bool, text: str, fix: str = "") -> None:
        nonlocal problems
        problems += not ok
        print(f"  [{'ok' if ok else 'FIX'}] {text}" + ("" if ok else f"\n        -> {fix}"))

    print(
        f"Computer: {platform.system()} {platform.machine()}, Python {platform.python_version()}\n"
    )
    line(
        (3, 12) <= sys.version_info[:2] < (3, 14),
        "Python is 3.12 or 3.13",
        "Run commands with 'uv run'. It brings the right Python.",
    )
    line(
        _run("git", "--version") is not None, "git is installed", "Get it from https://git-scm.com"
    )
    line(
        bool(_run("git", "config", "user.name")) and bool(_run("git", "config", "user.email")),
        "git knows your name and email",
        "See step 2 in docs/ONBOARDING.md.",
    )
    branch = _run("git", "branch", "--show-current")
    line(branch is not None, "you are inside the repo", "Go to the held-not-used folder first.")
    if branch == "main":
        print("  [note] You are on 'main'. Make a branch before you change anything.")
    if _run("git", "status", "--porcelain"):
        print("  [note] You have changes which are not committed. That is fine while working.")
    gpu = _run("nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader")
    print(f"  [note] GPU: {gpu or 'none, and you do not need one. All tests run on the CPU.'}")
    print("\nAll good. Try: uv run hnu demo" if not problems else f"\nThings to fix: {problems}")
    return 1 if problems else 0


CHECKS = {
    "format": ("-m", "ruff", "format", "--check", "-q"),
    "lint": ("-m", "ruff", "check", "-q"),
    "types": ("-m", "mypy"),
    "tests": ("-m", "pytest", "-m", "not gpu and not torch", "--cov=hnu", "--cov-fail-under=85"),
    "project rules": ("scripts/check_repo.py",),
    "big files and secrets": ("scripts/guard.py",),
}


def check() -> int:
    """The same checks as CI, so that nobody waits for GitHub to find a small mistake."""
    failed = []
    for name, command in CHECKS.items():
        done = subprocess.run(
            [sys.executable, *command],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            cwd=Path(__file__).parents[2],
            check=False,
        )
        print(f"  [{'ok' if done.returncode == 0 else 'FIX'}] {name}", flush=True)
        if done.returncode:
            failed.append(name)
            print((done.stdout + done.stderr).strip() + "\n")
    if "format" in failed or "lint" in failed:
        print("Quick fix: uv run ruff format && uv run ruff check --fix")
    print("\nReady to push." if not failed else f"\nFix first: {', '.join(failed)}")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    if isinstance(sys.stdout, io.TextIOWrapper):  # an old Windows console cannot print every letter
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(prog="hnu", description="Held, Not Used: helper commands")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo", help="see the idea of the paper in one minute, on a toy")
    commands.add_parser("doctor", help="check that your computer is ready")
    commands.add_parser("check", help="run the same checks as GitHub, before you push")
    return {"demo": demo, "doctor": doctor, "check": check}[parser.parse_args(argv).command]()


if __name__ == "__main__":
    sys.exit(main())
