import hashlib
import json
import shutil
from pathlib import Path

import pytest
import yaml

import freeze as freeze_script
from hnu.registration import (
    CODE,
    DATA,
    REGISTERED,
    SealedError,
    freeze,
    open_sealed,
    require_unsealed,
)

ROOT = Path(__file__).parents[1]


@pytest.fixture
def project(tmp_path):
    for name in REGISTERED:
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("x: 1\n")
    return tmp_path


def test_sealed_graphs_open_only_after_the_freeze(project):
    with pytest.raises(SealedError):
        require_unsealed(project)
    freeze(project)
    require_unsealed(project)
    with pytest.raises(SealedError):
        freeze(project)


def test_line_endings_do_not_matter_but_content_does(project):
    freeze(project)
    target = project / REGISTERED[0]
    target.write_bytes(b"x: 1\r\n")
    require_unsealed(project)
    target.write_text("x: 2\n")
    with pytest.raises(SealedError):
        require_unsealed(project)


def test_registered_numbers_fit_together():
    r = yaml.safe_load((ROOT / "configs/registered.yaml").read_text(encoding="utf-8"))
    hours = r["gpu_hours"]
    assert hours["cap"] == pytest.approx(sum(v for k, v in hours.items() if k != "cap"))
    planned = hours["setup_pilot_and_site"] + hours["main_run"] + hours["box_replication"]
    assert planned == 31
    assert r["graphs"]["nodes"][0] == max(r["pairs"]["late_choices"]) + 2
    pairs_per_map, walks_per_pair, models = 4, 2, r["h1"]["models_in_family"]
    prompts = r["graphs"]["target_eligible"] * pairs_per_map * walks_per_pair * models
    assert prompts * r["wordings"]["used_per_model"] == 25_600


def test_repo_lock_still_matches():
    if (ROOT / "registration/LOCK.json").exists():
        require_unsealed(ROOT)
    else:
        with pytest.raises(SealedError):
            require_unsealed(ROOT)


def test_an_empty_lock_opens_nothing(project):
    (project / "registration/LOCK.json").write_text('{"files": {}}')
    with pytest.raises(SealedError):
        require_unsealed(project)


def test_no_registered_number_changes_quietly():
    r = yaml.safe_load((ROOT / "configs/registered.yaml").read_text(encoding="utf-8"))
    del r["graphs"]["seed"]  # step 01 sets it
    text = json.dumps(r, sort_keys=True).encode()
    assert (
        hashlib.sha256(text).hexdigest()
        == "431f008c287c4e17d84835915b1b4c9b4a5b598f8d47a2057f8a840538db525f"
    )


def test_a_rule_added_after_the_freeze_is_seen(project):
    freeze(project)
    (project / "registration/REGISTRATION.md").write_text("late rule")
    with pytest.raises(SealedError, match="REGISTRATION"):
        require_unsealed(project)


def test_only_the_registered_data_file_opens(project):
    good, other = project / "sealed.json", project / "other.json"
    good.write_bytes(b"maps")
    other.write_bytes(b"other maps")
    known = {"sealed.json": hashlib.sha256(b"maps").hexdigest()}
    (project / DATA).write_text(json.dumps({"files": known}))
    with pytest.raises(SealedError):
        open_sealed(project, good)
    freeze(project)
    assert open_sealed(project, good) == b"maps"
    with pytest.raises(SealedError, match="not the file"):
        open_sealed(project, other)
    good.write_bytes(b"changed")
    with pytest.raises(SealedError, match="not the file"):
        open_sealed(project, good)


@pytest.mark.parametrize("empty", ["null", "~", "", "''"])
def test_empty_config_values_are_found(empty):
    assert freeze_script.empty_values(yaml.safe_load(f"a: 1\nb: {{c: {empty}}}")) == ["b.c"]


def test_an_empty_revision_stops_the_freeze(tmp_path):
    shutil.copytree(ROOT / "configs", tmp_path / "configs")
    (tmp_path / "configs/models.yaml").write_text("main: {m: {repo: x, revision: null}}\n")
    problems = freeze_script.not_ready(tmp_path)
    for word in ("revision", "sites.yaml", "wordings.yaml", "judge.py", "hooks.py", "graphs.json"):
        assert any(word in problem for problem in problems), word


@pytest.mark.parametrize("status", ["proposed", "proposed, needs two yes", "proposed with D-035"])
def test_an_open_decision_stops_the_freeze(tmp_path, status):
    shutil.copytree(ROOT / "configs", tmp_path / "configs")
    (tmp_path / "docs").mkdir()
    page = tmp_path / "docs/DECISIONS.md"
    page.write_text(f"| D-1 | day | rule | why | {status} |\n")
    assert any("proposed" in p for p in freeze_script.not_ready(tmp_path))
    page.write_text("| D-1 | day | rule | it was proposed before | accepted |\n")
    assert not any("proposed" in p for p in freeze_script.not_ready(tmp_path))


def test_the_judge_is_locked_too(project):
    code = project / CODE[0]
    code.parent.mkdir(parents=True)
    code.write_text("rule = 1")
    freeze(project)
    require_unsealed(project)
    code.write_text("rule = 2")
    with pytest.raises(SealedError, match=code.name):
        require_unsealed(project)


def test_the_four_main_models_do_not_change_quietly():
    main = yaml.safe_load((ROOT / "configs/models.yaml").read_text(encoding="utf-8"))["main"]
    assert [m["repo"] for m in main.values()] == [
        "Qwen/Qwen3.5-2B",
        "Qwen/Qwen3.5-4B",
        "google/gemma-4-E2B-it",
        "google/gemma-4-E4B-it",
    ]
