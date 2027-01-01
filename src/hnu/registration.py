"""The lock that keeps us honest.

`freeze` records a hash of every registered file. The sealed graphs refuse to open until the lock
exists and still matches, so no model can see them before the rules are fixed.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

REGISTERED = ("configs/registered.yaml", "configs/models.yaml", "registration/CORE_PLAN.md")
FOLDERS = ("configs", "registration")  # everything in them is locked, new files too
ANSWER = ("judge", "effects", "checks", "probes", "wrong_map", "swap", "stats")
INPUT = ("graphs", "generate", "pairs", "prompts", "hooks")
# The code which makes the questions, and the code which decides the answer, are locked too.
CODE = (*(f"src/hnu/{name}.py" for name in (*ANSWER, *INPUT)), "scripts/run_main.py")
DATA = "registration/graphs.json"  # {"files": {"<name>": "<sha256>"}} of the maps outside git
LOCK = "registration/LOCK.json"


class SealedError(RuntimeError):
    """Raised when someone tries to open sealed data too early, or after a registered file moved."""


def _sha(path: Path) -> str:
    # Hash text with LF line ends, so Windows and Linux agree.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def _locked_files(root: Path) -> set[str]:
    return {
        p.relative_to(root).as_posix()
        for folder in FOLDERS
        for p in (root / folder).rglob("*")
        if p.is_file() and not p.name.startswith(".") and p != root / LOCK
    } | {name for name in CODE if (root / name).exists()}


def freeze(root: Path, commit: str = "") -> dict[str, object]:
    lock = root / LOCK
    if lock.exists():
        raise SealedError("Already frozen. A change now needs an amendment in docs/DECISIONS.md.")
    names = sorted(_locked_files(root) | set(REGISTERED))
    missing = [n for n in names if not (root / n).exists()]
    if missing:
        raise FileNotFoundError(f"cannot freeze, missing: {missing}")
    data: dict[str, object] = {
        "frozen_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "commit": commit,
        "files": {n: _sha(root / n) for n in names},
    }
    lock.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def check(root: Path) -> list[str]:
    """Registered files changed or added since the freeze. Raises if there is no lock."""
    lock = root / LOCK
    if not lock.exists():
        raise SealedError("Not registered yet. Sealed graphs stay closed.")
    files: dict[str, str] = json.loads(lock.read_text(encoding="utf-8"))["files"]
    files = {**dict.fromkeys(REGISTERED, "not in the lock"), **files}
    changed = [n for n, h in files.items() if not (root / n).exists() or _sha(root / n) != h]
    return changed + sorted(_locked_files(root) - files.keys())  # a rule added after the freeze


def require_unsealed(root: Path) -> None:
    """Call this first in any code that opens a sealed graph."""
    changed = check(root)
    if changed:
        raise SealedError(f"Registered files changed after the freeze: {changed}")


def open_sealed(root: Path, data: Path) -> bytes:
    """The only door to sealed data: the lock must hold and the file must be the registered one."""
    require_unsealed(root)
    known: dict[str, str] = json.loads((root / DATA).read_text(encoding="utf-8"))["files"]
    content = data.read_bytes()
    if known.get(data.name) != hashlib.sha256(content).hexdigest():
        raise SealedError(f"{data.name} is not the file which was registered")
    return content
