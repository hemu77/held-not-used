import json
import subprocess

import pytest

from hnu.runlog import write_manifest


def test_runs_start_only_from_committed_code(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com"]
    (tmp_path / "a.txt").write_text("1")
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "."], check=True)
    subprocess.run([*git, "commit", "-qm", "x"], check=True)

    path = write_manifest(tmp_path / "run1", ticket="H-06", config={"k": 3}, seed=7)
    data = json.loads(path.read_text())
    assert (data["ticket"], data["seed"], data["config"]) == ("H-06", 7, {"k": 3})
    assert len(data["commit"]) == 40

    (tmp_path / "a.txt").write_text("2")
    with pytest.raises(RuntimeError, match="Commit"):
        write_manifest(tmp_path / "run2", ticket="H-06", config={}, seed=7)
