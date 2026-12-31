"""Freeze the rules: uv run python scripts/freeze.py --yes (ticket T-07 only)."""

import re
import subprocess
import sys
from pathlib import Path

from hnu.registration import REGISTERED, freeze

if "--yes" not in sys.argv:
    sys.exit("This locks the rules for good. Read ticket T-07 first, then add --yes.")

root = Path(__file__).parents[1]
git = ["git", "-C", str(root)]
if subprocess.check_output([*git, "status", "--porcelain"]):
    sys.exit("Commit everything first.")
listed = subprocess.check_output([*git, "ls-files", "-z", "configs", "registration"])
names = set(listed.decode().split("\0")) - {""}
for name in REGISTERED[:2]:
    text = re.sub(r"#.*", "", (root / name).read_text(encoding="utf-8"))
    if re.search(r":\s*null\b", text):
        sys.exit(f"{name} still has an empty value (null). Fill it before the freeze.")
print(freeze(root, extra=tuple(sorted(names - set(REGISTERED)))))
