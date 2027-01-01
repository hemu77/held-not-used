"""Freeze the rules: uv run python scripts/freeze.py --yes (step 10 only)."""

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

from hnu.registration import CODE, DATA, freeze


def empty_values(value: Any, name: str = "") -> list[str]:
    """Every place in a config which is still null. YAML has several ways to write it."""
    if isinstance(value, dict):
        return [e for k, v in value.items() for e in empty_values(v, f"{name}.{k}".strip("."))]
    if isinstance(value, list):
        return [e for i, v in enumerate(value) for e in empty_values(v, f"{name}[{i}]")]
    return [name] if value is None or value == "" else []


def not_ready(root: Path) -> list[str]:
    configs = {
        n: yaml.safe_load((root / f"configs/{n}.yaml").read_text("utf-8"))
        for n in ("registered", "models")
    }
    bad = [f"{n}.yaml: {e} is empty" for n, c in configs.items() for e in empty_values(c)]
    for name, model in configs["models"]["main"].items():
        if not re.fullmatch(r"[0-9a-f]{40}", str(model["revision"])):
            bad.append(f"models.yaml: {name} needs the full 40-letter revision")
    configs_needed = tuple(
        f"configs/{n}" for n in ("sites.yaml", "wordings.yaml", "probes.yaml", "prompts")
    )
    papers = ("registration/REGISTRATION.md", DATA, "docs/power.md")
    for needed in (*papers, *configs_needed, *CODE):
        if not (root / needed).exists():
            bad.append(f"{needed} is missing")
    decisions = root / "docs/DECISIONS.md"
    if decisions.exists() and re.search(
        r"\|\s*proposed\b[^|]*\|\s*$", decisions.read_text("utf-8"), re.M
    ):
        bad.append("docs/DECISIONS.md still has a proposed decision")
    return bad


if __name__ == "__main__":
    here = Path(__file__).parents[1]
    git = ["git", "-C", str(here)]
    if found := not_ready(here):
        sys.exit("Not ready to freeze:\n" + "\n".join(f"- {f}" for f in found))
    if "--yes" not in sys.argv:
        sys.exit("Ready. This locks the rules for good. Read step 10 first, then add --yes.")
    if subprocess.check_output([*git, "status", "--porcelain"]):
        sys.exit("Commit everything first.")
    print(freeze(here, subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()))
