"""Stops big files, secrets, sealed data and raw attack text from entering git."""

import re
import subprocess
import sys
from pathlib import Path

LIMIT = 2_000_000
ALLOWED_BIG = {"media/held-not-used-explained.mp4"}
SECRET = re.compile(r"hf_[A-Za-z0-9]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{30,}")
FORBIDDEN = ("data/", "runs/raw/", "attacks/raw/")

files = subprocess.run(["git", "ls-files", "-c"], capture_output=True, text=True, check=True)
bad = []
for name in files.stdout.splitlines():
    path = Path(name)
    if not path.is_file():
        continue
    if name.startswith(FORBIDDEN):
        bad.append(f"{name}: must stay on CyVerse, not in git")
    if path.stat().st_size > LIMIT and name not in ALLOWED_BIG:
        bad.append(f"{name}: larger than 2 MB")
    if path.stat().st_size <= LIMIT and SECRET.search(path.read_text("utf-8", "ignore")):
        bad.append(f"{name}: looks like a secret token")
sys.exit("\n".join(bad) or 0)
