"""Creates or updates the labels from .github/labels.yml. Needs `gh`, signed in.

uv run python scripts/sync_labels.py
"""

import subprocess
from pathlib import Path

import yaml

FILE = Path(__file__).parents[1] / ".github/labels.yml"

if __name__ == "__main__":
    for name, value in yaml.safe_load(FILE.read_text(encoding="utf-8")).items():
        colour, meaning = value.split(", ", 1)
        subprocess.run(
            ["gh", "label", "create", name, "--color", colour, "--description", meaning, "--force"],
            check=True,
        )
