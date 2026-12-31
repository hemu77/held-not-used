import hashlib
import json
from pathlib import Path

import pytest
import yaml

from hnu.registration import REGISTERED, SealedError, freeze, require_unsealed
from hnu.stats import ALPHA_CLAIM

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


def test_registered_numbers_match_the_plan():
    r = yaml.safe_load((ROOT / "configs/registered.yaml").read_text(encoding="utf-8"))
    assert r["alpha"]["per_claim"] == pytest.approx(ALPHA_CLAIM)
    assert (r["graphs"]["development"], r["graphs"]["sealed"], r["graphs"]["target_eligible"]) == (
        150,
        900,
        400,
    )
    assert (r["h1"]["min_models_passing"], r["h1"]["min_decline_q"]) == (3, 0.05)
    assert (r["h2"]["min_auroc_gain"], r["h2"]["min_first_error_walks"]) == (0.05, 150)
    assert (r["h3"]["min_successes_per_model"], r["h3"]["benign_audit_tasks"]) == (300, 408)
    slots = r["h3"]["blackbox"]
    assert slots["cases"] * slots["queries"] * slots["systems"] * slots["models"] == 1_120_000
    assert sum(r["compute_gpu_hours"].values()) == 246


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
    del r["graphs"]["seed"]  # T-01 sets it
    text = json.dumps(r, sort_keys=True).encode()
    assert (
        hashlib.sha256(text).hexdigest()
        == "42f8195d8922c83776e84f8ab62eb7b274cdbae0af552a44fe639d03f066b657"
    )
