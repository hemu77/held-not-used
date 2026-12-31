"""Stops big files, secrets, sealed data and raw attack text from entering git."""

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

LIMIT = 2_000_000
ALLOWED_BIG = {
    "media/held-not-used-explained.mp4": (
        "d890b38ebd811cb8c6a97247295955b554ac33419d6e42e258e59edf96bf981d"
    )
}
SECRET = re.compile(
    r"hf_[A-Za-z0-9]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9_-]{30,}"
    r"|wandb_v1_\w{30,}|AKIA[0-9A-Z]{16}|AIza[\w-]{35}|xox[abprs]-[\w-]{20,}|PRIVATE KEY-{5}"
)
FORBIDDEN = ("data/", "runs/raw/", "attacks/raw/")

os.chdir(Path(__file__).parents[1])
# -o: also new files which are not added yet. -z: names with an umlaut stay as they are.
files = subprocess.check_output(["git", "ls-files", "-z", "-c", "-o", "--exclude-standard"])
bad = []
if base := os.environ.get("GITHUB_BASE_REF"):
    log = subprocess.check_output(["git", "log", "-p", f"origin/{base}..HEAD"])
    if SECRET.search(log.decode("utf-8", "ignore")):
        bad.append("An earlier commit has a secret token. Revoke the token now")
for name in os.fsdecode(files).split("\0"):
    path = Path(name)
    if not path.is_file():
        continue
    if name.startswith(FORBIDDEN):
        bad.append(f"{name}: must stay on CyVerse, not in git")
    if path.suffix != ".py" and "sealed" in name.lower():
        bad.append(f"{name}: sealed data stays outside git")
    if path.stat().st_size > LIMIT and (
        hashlib.sha256(path.read_bytes()).hexdigest() != ALLOWED_BIG.get(name)
    ):
        bad.append(f"{name}: larger than 2 MB")
    if path.stat().st_size <= LIMIT and SECRET.search(path.read_text("utf-8", "ignore")):
        bad.append(f"{name}: looks like a secret token")
sys.exit("\n".join(bad) or 0)
