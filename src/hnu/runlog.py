"""Every run leaves a manifest. A number without a manifest does not enter the paper."""

from __future__ import annotations

import json
import platform
import subprocess
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout.strip()


def write_manifest(out_dir: Path, *, ticket: str, config: dict[str, Any], seed: int) -> Path:
    """Refuses to start from uncommitted code, so each result maps to one commit."""
    new_code = _git("status", "--porcelain", "--", ":/src", ":/scripts", ":/configs")
    if new_code or _git("status", "--porcelain", "--untracked-files=no"):
        raise RuntimeError("Commit your changes first. Runs start only from clean code.")
    out_dir.mkdir(parents=True, exist_ok=False)
    path = out_dir / "manifest.json"
    manifest = {
        "ticket": ticket,
        "commit": _git("rev-parse", "HEAD"),
        "started_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "seed": seed,
        "python": platform.python_version(),
        "config": config,
    }
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path
