"""Rules of this project which normal linters do not know: uv run python scripts/check_repo.py"""

from __future__ import annotations

import ast
import csv
import re
import sys
from pathlib import Path

import yaml

import build_library
import sync_agents

# [a](b), [a](b "title"), [a]: b, and href or src in HTML.
LINK = re.compile(
    r"""\]\(\s*<?([^)\s>]+)>?(?:\s+["'][^)]*)?\)|^ {0,3}\[[^\]]+\]:\s*<?([^\s>]+)"""
    r"""|(?:href|src)=["']([^"']+)""",
    re.MULTILINE,
)
GPU_HOUR_CAP = 59.8  # D-029
SKIP = {".venv", ".git", "node_modules"}
# Anything that tells a reviewer who we are. Checked in the paper and the registration.
IDENTITY = re.compile(
    r"hemu|kilaru|hemanth|teeyansh|jeffin|github\.com|held-not-used"
    r"|arizona|tucson|los angeles|\bucla\b|hoffman ?2|cyverse|\bpuma\b",
    re.IGNORECASE,
)
OVERCLAIM = re.compile(
    r"\bfirst[- ]ever\b|\bnovel\b|\bgroundbreaking\b|\bguarantee[sd]?\b", re.IGNORECASE
)
RUN_COLUMNS = [
    "run_id",
    "ticket",
    "commit",
    "model",
    "card",
    "gpu_hours",
    "status",
    "output_path",
    "notes",
]


def _files(root: Path, pattern: str) -> list[Path]:
    return [p for p in sorted(root.rglob(pattern)) if not SKIP & set(p.relative_to(root).parts)]


def _slug(heading: str) -> str:
    text = re.sub(r"[`*\[\]]|\(http[^)]*\)", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def _anchors(text: str) -> set[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    slugs = {_slug(h) for h in re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE)}
    return slugs | set(re.findall(r'<a id="([^"]+)"', text))


def links(root: Path) -> list[str]:
    bad = []
    for path in _files(root, "*.md"):
        text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
        text = re.sub(r"`[^`\n]*`", "", text)
        for link in ("".join(found) for found in LINK.findall(text)):
            if re.match(r"[a-z]+:", link):
                continue
            file, _, anchor = link.partition("#")
            target = path.parent / file if file else path
            name = path.relative_to(root).as_posix()
            if not target.exists():
                bad.append(f"{name}: broken link {link}")
            elif (
                anchor
                and target.suffix == ".md"
                and anchor not in _anchors(target.read_text(encoding="utf-8"))
            ):
                bad.append(f"{name}: no heading for {link}")
    return bad


def citations(root: Path) -> list[str]:
    bib = root / "paper/refs.bib"
    keys = re.findall(r"^@\w+\{([^,]+),", bib.read_text(encoding="utf-8"), re.MULTILINE)
    bad = [f"refs.bib: {k} is there twice" for k in sorted({k for k in keys if keys.count(k) > 1})]
    for path in _files(root / "paper", "*.tex"):
        for group in re.findall(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}", _tex(path)):
            bad += [
                f"{path.name}: \\cite{{{k.strip()}}} is not in refs.bib"
                for k in group.split(",")
                if k.strip() not in keys and k.strip() != "*"
            ]
    return bad


def _tex(path: Path) -> str:
    """LaTeX without comments."""
    return re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8"))


def anonymous_and_modest(root: Path) -> list[str]:
    bad = []
    registration = root / "registration/REGISTRATION.md"
    text_files = {".tex", ".md", ".txt", ".svg"}
    public = [p for p in _files(root / "paper", "*") if p.suffix in text_files]
    for path in public + ([registration] if registration.exists() else []):
        # Comments count too: the LaTeX source can be uploaded with the paper.
        text = re.sub(r"[\s~]+", " ", path.read_text(encoding="utf-8", errors="ignore"))
        bad += [
            f"{path.name}: '{m}' can show who we are" for m in sorted(set(IDENTITY.findall(text)))
        ]
        if path.suffix == ".tex":
            bad += [
                f"{path.name}: '{m}' claims too much"
                for m in sorted(set(OVERCLAIM.findall(_tex(path))))
            ]
    return bad


def runs(root: Path) -> list[str]:
    with (root / "runs/registry.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
        f.seek(0)
        header = next(csv.reader(f))
    if header != RUN_COLUMNS:
        return ["runs/registry.csv: the header was changed"]
    bad = []
    for n, row in enumerate(rows, 2):
        if not re.fullmatch(r"[0-9a-f]{40}", row["commit"] or ""):
            bad.append(f"runs/registry.csv line {n}: commit must be the full 40 letters")
        if row["status"] not in {"done", "failed", "stopped"}:
            bad.append(f"runs/registry.csv line {n}: status must be done, failed or stopped")
        if not re.fullmatch(r"\d+(\.\d+)?", row["gpu_hours"] or ""):
            bad.append(f"runs/registry.csv line {n}: gpu_hours must be a number")
    if not bad and (used := sum(float(r["gpu_hours"]) for r in rows)) > GPU_HOUR_CAP:
        bad.append(f"runs/registry.csv: {used:.1f} GPU-hours used, the cap is {GPU_HOUR_CAP}")
    ids = [r["run_id"] for r in rows]
    return bad + [
        f"runs/registry.csv: {i} is there twice"
        for i in sorted({i for i in ids if ids.count(i) > 1})
    ]


def sealed_data(root: Path) -> list[str]:
    """Code which names a sealed file must also ask the lock."""
    bad = []
    for path in _files(root / "src", "*.py") + _files(root / "scripts", "*.py"):
        if path.name in {
            "check_repo.py",
            "guard.py",
            "registration.py",
            "generate.py",
            "freeze.py",
        }:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        docs = {
            id(node.body[0].value)
            for node in ast.walk(tree)
            if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef)
            and node.body
            and isinstance(node.body[0], ast.Expr)
        }
        names_it = any(
            isinstance(n, ast.Constant)
            and isinstance(n.value, str)
            and re.search(r"sealed|^data(/|$)", n.value, re.I)
            for n in ast.walk(tree)
            if id(n) not in docs
        )
        asks = any(
            isinstance(n, ast.Call)
            and ast.unparse(n.func).endswith(("require_unsealed", "open_sealed"))
            for n in ast.walk(tree)
        )
        if names_it and not asks:
            bad.append(f"{path.name}: names sealed data but never calls require_unsealed()")
    return bad


def switched_off_tests(root: Path) -> list[str]:
    off = {"skip", "skipif", "xfail", "importorskip", "skipTest", "collect_ignore"}
    return [
        f"{p.name}: a test is switched off with skip or xfail. Fix it or remove it openly"
        for p in _files(root / "tests", "*.py")
        if any(
            getattr(n, "attr", getattr(n, "id", "")) in off
            for n in ast.walk(ast.parse(p.read_text(encoding="utf-8")))
        )
    ]


def protected_tests(root: Path) -> list[str]:
    """Tests which guard the science. They may not be renamed, removed or moved to the GPU."""
    there = {
        n.name: any("gpu" in ast.unparse(d) for d in n.decorator_list)
        for p in _files(root / "tests", "test_*.py")
        for n in ast.walk(ast.parse(p.read_text(encoding="utf-8")))
        if isinstance(n, ast.FunctionDef)
    }
    listed = (root / "tests/protected_tests.txt").read_text(encoding="utf-8").split()
    return [
        f"protected test {n} is missing or moved to the GPU" for n in listed if there.get(n, True)
    ]


def agents(root: Path) -> list[str]:
    old = sync_agents.out_of_date(root)
    return [f".codex/agents: {old} not up to date. Run scripts/sync_agents.py"] if old else []


def library(root: Path) -> list[str]:
    return build_library.out_of_date(root)


def github_files(root: Path) -> list[str]:
    """GitHub ignores a broken form or workflow without telling anybody."""
    bad = []
    for path in _files(root / ".github", "*.yml"):
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as error:
            bad.append(f"{path.name}: not valid YAML, {str(error).splitlines()[0]}")
    return bad


def issue_forms(root: Path) -> list[str]:
    """GitHub hides a form which breaks its rules, although the YAML is valid."""
    kinds = {"markdown", "textarea", "input", "dropdown", "checkboxes"}
    bad = []
    for path in _files(root / ".github/ISSUE_TEMPLATE", "[0-9]*.yml"):
        form = yaml.safe_load(path.read_text(encoding="utf-8"))
        body = form.get("body") or []
        ids = [part.get("id") for part in body if part.get("id")]
        if not form.get("name") or not form.get("description") or len(ids) != len(set(ids)):
            bad.append(f"{path.name}: name, description or a unique id is missing")
        for part in body:
            inside = part.get("attributes", {})
            options = inside.get("options", [])
            if part.get("type") not in kinds or not (inside.get("label") or inside.get("value")):
                bad.append(f"{path.name}: wrong type or no label in {part.get('id')}")
            if part.get("type") == "dropdown" and not all(isinstance(o, str) for o in options):
                bad.append(f"{path.name}: put quotes around the options of {part.get('id')}")
    return bad


CHECKS = (
    issue_forms,
    links,
    github_files,
    library,
    citations,
    anonymous_and_modest,
    runs,
    sealed_data,
    switched_off_tests,
    protected_tests,
    agents,
)


def main(root: Path) -> int:
    problems = 0
    for check in CHECKS:
        try:
            found = check(root)
        except Exception as error:  # the other checks must still run
            found = [f"{type(error).__name__}: {error}"]
        problems += len(found)
        print(f"[{'ok' if not found else 'FIX'}] {check.__name__.replace('_', ' ')}")
        for item in found:
            print(f"      {item}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # Windows cannot print every letter
    sys.exit(main(Path(__file__).parents[1]))
