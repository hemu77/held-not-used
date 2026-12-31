"""The checkers are code too. Each rule is shown one good and one bad case."""

import shutil
from pathlib import Path

import pytest
import yaml

import check_pr
import check_repo
import sync_agents

ROOT = Path(__file__).parents[1]
GOOD = "Closes #4\n- [x] done\n## For the reviewer\n- [ ] I ran it"


@pytest.fixture
def repo(tmp_path):
    for name in ("paper", "runs", "src", ".claude", ".codex"):
        shutil.copytree(ROOT / name, tmp_path / name, ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("tests", "registration"):
        (tmp_path / name).mkdir()
    return tmp_path


def test_this_repo_passes():
    assert check_repo.main(ROOT) == 0


def test_links(repo):
    (repo / "a.md").write_text("# One two\n[x](#one-two) [y](b.md) [z](#gone) [w](https://e.org)\n")
    assert check_repo.links(repo) == ["a.md: broken link b.md", "a.md: no heading for #gone"]


def test_citations(repo):
    tex = repo / "paper/sections/intro.tex"
    tex.write_text("\\citep[see][]{arghal, nobody2020} % \\cite{in_a_comment}\n")
    assert check_repo.citations(repo) == ["intro.tex: \\cite{nobody2020} is not in refs.bib"]


@pytest.mark.parametrize("text", ["% ask Jeffin", "We thank UCLA.", "https://github.com/x/y"])
def test_names_in_the_paper_are_caught(repo, text):
    (repo / "paper/sections/intro.tex").write_text(text)
    assert "who we are" in check_repo.anonymous_and_modest(repo)[0]


def test_big_words_are_caught(repo):
    (repo / "paper/sections/intro.tex").write_text("A novel method.")
    assert check_repo.anonymous_and_modest(repo) == ["intro.tex: 'novel' claims too much"]


def test_run_list(repo):
    table = repo / "runs/registry.csv"
    good = f"r1,H-04,{'a' * 40},m,A100,1.5,done,p,\n"
    table.write_text(table.read_text() + good)
    assert check_repo.runs(repo) == []
    table.write_text(table.read_text() + "r1,H-04,main,m,A100,?,fine,p,\n")
    assert len(check_repo.runs(repo)) == 4


def test_the_hour_cap(repo):
    table = repo / "runs/registry.csv"
    row = f"step-08,{'a' * 40},m,A100,30,done,p,\n"
    table.write_text(table.read_text() + "r1," + row)
    assert check_repo.runs(repo) == []
    table.write_text(table.read_text() + "r2," + row)
    assert "the cap is 59.8" in check_repo.runs(repo)[0]


def test_sealed_data_needs_the_lock(repo):
    code = repo / "src/hnu/new.py"
    code.write_text('"""Reads the sealed graphs."""\n')
    assert check_repo.sealed_data(repo) == []
    code.write_text('PATH = "data/sealed.json"\n')
    assert "require_unsealed" in check_repo.sealed_data(repo)[0]


def test_switched_off_tests_are_caught(repo):
    (repo / "tests/test_x.py").write_text("@pytest.mark.skip\ndef test_a(): ...\n")
    assert len(check_repo.switched_off_tests(repo)) == 1


def test_agent_copies_stay_the_same(repo):
    assert sync_agents.out_of_date(repo) == []
    (repo / ".codex/agents/builder.toml").write_text("changed")
    assert sync_agents.out_of_date(repo) == ["builder.toml"]


@pytest.mark.parametrize(
    ("body", "draft", "count"),
    [
        (GOOD, False, 0),
        ("No issue: fixes a typo\n- [x] done", False, 0),
        ("- [x] done", False, 1),
        ("Closes #4\n- [ ] tests\n- [x] done", False, 1),
        ("Closes #4\n- [ ] tests", True, 0),
        ("Closes #4", False, 1),
        ("<!-- Closes #4 -->\n- [x] done", False, 1),
        ("", False, 2),
    ],
)
def test_pull_request_text(body, draft, count):
    assert len(check_pr.problems(body, draft)) == count


TEMPLATE = (ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8")
FILLED = (
    TEMPLATE.replace("Closes #", "No issue: my first change")
    .replace("- [ ] `uv", "- [x] `uv")
    .replace("- [ ] A new", "- [x] A new")
    .replace("- [ ] Nothing", "- [x] Nothing")
    .replace("- [ ] Every paper", "- [x] Every paper")
    .replace("- [ ] No sealed", "- [x] No sealed")
    .replace("- [ ] I wrote", "- [x] I wrote")
    .replace("**AI help:**", "**AI help:** nothing")
)


def test_the_real_form_passes_when_filled_and_fails_when_not():
    assert check_pr.problems(FILLED, draft=False, template=TEMPLATE) == []
    assert len(check_pr.problems(TEMPLATE, draft=False, template=TEMPLATE)) == 8


def test_a_removed_box_or_empty_ai_line_is_caught():
    cut = "\n".join(line for line in FILLED.splitlines() if "No sealed map" not in line)
    assert "This box was removed" in check_pr.problems(cut, draft=False, template=TEMPLATE)[0]
    silent = FILLED.replace("**AI help:** nothing", "**AI help:**")
    assert "AI help" in check_pr.problems(silent, draft=False, template=TEMPLATE)[0]


def test_ci_still_runs_every_check():
    """Someone could make CI green by taking a step out. Then this test is red."""
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    flow = yaml.safe_load(text)
    assert set(flow[True]) == {"pull_request", "push"}  # YAML reads the word "on" as True
    assert set(flow["jobs"]["all-green"]["needs"]) == {"quality", "tests", "paper"}
    steps = [s.get("run", "") for job in flow["jobs"].values() for s in job["steps"]]
    for command in (
        "ruff format --check",
        "ruff check",
        "mypy",
        "scripts/check_repo.py",
        "scripts/guard.py",
        "--cov-fail-under=85",
        "latexmk",
    ):
        assert any(command in s for s in steps), command


def test_protected_tests_cannot_disappear(repo):
    shutil.rmtree(repo / "tests")
    shutil.copytree(ROOT / "tests", repo / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    assert check_repo.protected_tests(repo) == []
    file = repo / "tests/test_swap.py"
    text = file.read_text(encoding="utf-8")
    name = "def test_a_swap_effect_keeps_its_sign"
    file.write_text(text.replace(name, "def old_one"), encoding="utf-8")
    assert len(check_repo.protected_tests(repo)) == 1
    file.write_text(text.replace(name, "@pytest.mark.gpu\n" + name), encoding="utf-8")
    assert len(check_repo.protected_tests(repo)) == 1
