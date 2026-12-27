"""Freeze the rules: uv run python scripts/freeze.py --yes (ticket T-07 only)."""

import sys
from pathlib import Path

from hnu.registration import REGISTERED, freeze

if "--yes" not in sys.argv:
    sys.exit("This locks the rules for good. Read ticket T-07 first, then add --yes.")

root = Path(__file__).parents[1]
folders = ("configs", "registration")
names = {
    p.relative_to(root).as_posix() for d in folders for p in (root / d).rglob("*") if p.is_file()
}
print(freeze(root, extra=tuple(sorted(names - set(REGISTERED)))))
