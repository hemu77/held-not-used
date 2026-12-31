"""The agent team is written one time, in .claude/agents. This makes the Codex copies.

uv run python scripts/sync_agents.py
"""

from __future__ import annotations

import json
from pathlib import Path

import yaml


def codex_files(root: Path) -> dict[str, str]:
    """What each .codex/agents/*.toml must contain."""
    out = {}
    for path in sorted((root / ".claude/agents").glob("*.md")):
        _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
        meta = yaml.safe_load(head)
        if "'''" in body:
            raise ValueError(f"{path.name}: ''' is not allowed, it breaks the Codex file")
        out[f"{path.stem}.toml"] = (
            f"# Made by scripts/sync_agents.py from .claude/agents/{path.name}. Do not edit here.\n"
            f"name = {json.dumps(meta['name'])}\n"
            f"description = {json.dumps(meta['description'])}\n"
            f"developer_instructions = '''\n{body.strip()}\n'''\n"
        )
    return out


def out_of_date(root: Path) -> list[str]:
    folder = root / ".codex/agents"
    want = codex_files(root)
    have = {p.name: p.read_text(encoding="utf-8") for p in folder.glob("*.toml")}
    return sorted(n for n in want.keys() | have.keys() if want.get(n) != have.get(n))


if __name__ == "__main__":
    here = Path(__file__).parents[1]
    target = here / ".codex/agents"
    target.mkdir(parents=True, exist_ok=True)
    wanted = codex_files(here)
    for old in target.glob("*.toml"):
        if old.name not in wanted:
            old.unlink()
    for name, text in wanted.items():
        (target / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(wanted)} agents written to .codex/agents")
