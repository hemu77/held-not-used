"""The lock that keeps us honest.

`freeze` records a hash of every registered file. The sealed graphs refuse to open until the lock
exists and still matches, so no model can see them before the rules are fixed.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

REGISTERED = ("configs/registered.yaml", "configs/models.yaml", "registration/PLAN.md")
LOCK = "registration/LOCK.json"


class SealedError(RuntimeError):
    """Raised when someone tries to open sealed data too early, or after a registered file moved."""


def _sha(path: Path) -> str:
    # Hash text with LF line ends, so Windows and Linux agree.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def freeze(root: Path, extra: tuple[str, ...] = ()) -> dict[str, object]:
    lock = root / LOCK
    if lock.exists():
        raise SealedError("Already frozen. A change now needs an amendment in docs/DECISIONS.md.")
    names = (*REGISTERED, *extra)
    missing = [n for n in names if not (root / n).exists()]
    if missing:
        raise FileNotFoundError(f"cannot freeze, missing: {missing}")
    data: dict[str, object] = {
        "frozen_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "files": {n: _sha(root / n) for n in names},
    }
    lock.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def check(root: Path) -> list[str]:
    """Registered files that changed since the freeze. Raises if there is no lock."""
    lock = root / LOCK
    if not lock.exists():
        raise SealedError("Not registered yet. Sealed graphs stay closed.")
    files: dict[str, str] = json.loads(lock.read_text(encoding="utf-8"))["files"]
    files = {**dict.fromkeys(REGISTERED, "not in the lock"), **files}
    return [n for n, h in files.items() if not (root / n).exists() or _sha(root / n) != h]


def require_unsealed(root: Path) -> None:
    """Call this first in any code that opens a sealed graph."""
    changed = check(root)
    if changed:
        raise SealedError(f"Registered files changed after the freeze: {changed}")
