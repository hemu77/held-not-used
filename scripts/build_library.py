"""The research library has one source, docs/research/papers.json. This makes everything else.

It writes the paper cards at the end of each area page, the table of all papers, and refs.bib.
In a page you can write [@key]. It becomes a link to that paper.

uv run python scripts/build_library.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

Paper = dict[str, Any]
AREAS = {
    "held": "1_held_or_used.md",
    "maps": "2_maps_and_planning.md",
    "methods": "3_probes_and_swaps.md",
    "state": "4_state_and_hybrids.md",
    "warning": "5_warning_and_statistics.md",
    "security": "6_agent_security.md",
}
LEVELS = {"start": "Start with these", "core": "Core papers", "deeper": "Go deeper"}
READ = {
    "abstract": "only the abstract",
    "excerpts": "parts of the text",
    "full text": "the full text",
}
MARK = "<!-- cards:"
FIELDS = {
    "question": "Question",
    "did": "What they did",
    "found": "What they found",
    "for_us": "For our paper",
    "careful": "Careful",
}
JOURNALS = {
    "Advances in Methods and Practices in Psychological Science",
    "Computational Linguistics",
    "European Journal of Neuroscience",
    "Frontiers in Systems Neuroscience",
    "Nature Human Behaviour",
    "Nature Neuroscience",
    "Neuron",
    "Psychological Review",
    "SSRN Electronic Journal",
    "TACL",
}
TEX = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "≠": r"$\neq$", "\u2010": "-"}


def load(root: Path) -> list[Paper]:
    papers: list[Paper] = json.loads(
        (root / "docs/research/papers.json").read_text(encoding="utf-8")
    )
    return papers


def family(name: str) -> str:
    return name.split(",")[0].strip(" {}")


def short(p: Paper) -> str:
    names = [family(a) for a in p["authors"]]
    who = names[0] if len(names) == 1 else " and ".join(names)
    if len(names) > 2 or "others" in names:
        who = f"{names[0]} et al."
    return f"{who} ({p['year']})"


def url(p: Paper) -> str:
    if p["arxiv"]:
        return f"https://arxiv.org/abs/{p['arxiv']}"
    return f"https://doi.org/{p['doi']}" if p["doi"] else str(p.get("url") or p["consensus"])


def anchor(p: Paper) -> str:
    return f"{AREAS[p['areas'][0]]}#{p['key']}"


def expand(text: str, page: str, papers: list[Paper]) -> str:
    """[@key] or [@a; @b] becomes a link to the card. Inside `code` it stays."""
    by_key = {p["key"]: p for p in papers}

    def link(key: str) -> str:
        p = by_key[key]
        file, _, name = anchor(p).partition("#")
        return f"[{short(p)}]({'' if file == page else file}#{name})"

    def group(match: re.Match[str]) -> str:
        return ", ".join(link(k) for k in re.findall(r"@([\w-]+)", match.group()))

    # A link which is there already gets the present name and year.
    text = re.sub(
        r"\[[^\[\]]*\(\d{4}\)\]\([\w.]*#([\w-]+)\)",
        lambda m: link(m[1]) if m[1] in by_key else m[0],
        text,
    )
    return re.sub(r"(?<!`)\[@[\w-]+(?:; ?@[\w-]+)*\]", group, text)


def unknown_keys(root: Path, papers: list[Paper]) -> list[str]:
    keys = {p["key"] for p in papers}
    bad = []
    for path in sorted((root / "docs").rglob("*.md")):
        text = re.sub(r"`[^`\n]*`", "", path.read_text(encoding="utf-8"))
        for found in re.findall(r"\[@[^\]]*\]", text):
            good = re.fullmatch(r"\[@[\w-]+(?:; ?@[\w-]+)*\]", found)
            if not good or not set(re.findall(r"@([\w-]+)", found)) <= keys:
                bad.append(f"{path.name}: {found} is not a known key. Write [@a] or [@a; @b]")
    return bad


def card(p: Paper) -> str:
    status = "preprint, not peer reviewed" if p["preprint"] else "published"
    consensus = f"[Consensus]({p['consensus']}) · " if p["consensus"] else ""
    lines = [
        f'<a id="{p["key"]}"></a>',
        "",
        f"#### {p['title']}",
        "",
        f"{short(p)[:-1]}, {p['venue']}, {status}). [Paper]({url(p)}) · "
        f"{consensus}Tests {', '.join(p['tests'])} · "
        f"We read {READ[p['read']]} · BibTeX key `{p['key']}`",
        "",
    ]
    lines += [f"- **{name}:** {p[field]}" for field, name in FIELDS.items() if p[field]]
    return "\n".join(lines) + "\n"


def area_page(area: str, old: str, papers: list[Paper]) -> str:
    page = AREAS[area]
    if old.count(MARK) != 1:
        raise ValueError(f"{page}: put the line '{MARK} ... -->' back, one time")
    head = expand(old.split(MARK)[0], page, papers).rstrip()
    out = [
        head,
        "",
        f"{MARK} made by scripts/build_library.py from papers.json. Do not edit below. -->",
        "",
    ]
    mine = [p for p in papers if p["areas"][0] == area]
    for level, title in LEVELS.items():
        out += [f"### {title}", ""]
        out += [card(p) for p in mine if p["level"] == level]
    shared = [p for p in papers if area in p["areas"][1:]]
    if shared:
        out += ["### Also important here, with the card on another page", ""]
        out += [f"- [{short(p)}]({anchor(p)}): {p['title']}" for p in shared]
        out += [""]
    return "\n".join(out).rstrip() + "\n"


def table(papers: list[Paper]) -> str:
    unread = sum(p["read"] != "full text" for p in papers)
    preprints = sum(bool(p["preprint"]) for p in papers)
    rows = [
        "# All papers",
        "",
        f"{len(papers)} papers, newest first. {preprints} are preprints, so nobody has "
        f"reviewed them yet. For {unread} of them we have **not** read the full text. Before you "
        "cite one in our paper, open it and read the part you cite.",
        "",
        "Use Ctrl+F to search. The name goes to our notes, the title goes to the paper.",
        "",
        "| Paper | Title | Venue | Area | Tests | Read so far |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    newest = sorted(papers, key=lambda p: (p["date"] or f"{p['year']}-00", p["key"]), reverse=True)
    for p in newest:
        title = p["title"].replace("|", r"\|")
        rows.append(
            f"| [{short(p)}]({anchor(p)}) | [{title}]({url(p)}) | {p['venue']} "
            f"| {', '.join(p['areas'])} | {', '.join(p['tests'])} | {p['read']} |"
        )
    return "\n".join(rows) + "\n"


def bibtex(papers: list[Paper]) -> str:
    def tex(text: str) -> str:
        return "".join(TEX.get(c, c) for c in text)

    out = ["% Made by scripts/build_library.py from docs/research/papers.json. Do not edit here."]
    for p in sorted(papers, key=lambda p: str(p["key"])):
        arxiv_only = p["venue"] == "arXiv" and p["arxiv"]
        where = f"arXiv preprint arXiv:{p['arxiv']}" if arxiv_only else p["venue"]
        article = p["preprint"] or arxiv_only or p["venue"] in JOURNALS
        kind, field = ("article", "journal") if article else ("inproceedings", "booktitle")
        out += [
            "",
            f"@{kind}{{{p['key']},",
            f"  title = {{{{{tex(p['title'])}}}}},",
            f"  author = {{{tex(' and '.join(p['authors']))}}},",
            f"  {field} = {{{tex(where)}}},",
            f"  year = {{{p['year']}}},",
            f"  url = {{{url(p)}}},",
            "}",
        ]
    return "\n".join(out) + "\n"


def problems(papers: list[Paper]) -> list[str]:
    bad = []
    keys = [p["key"] for p in papers]
    bad += [f"{k} is there twice" for k in sorted({k for k in keys if keys.count(k) > 1})]
    for field in ("consensus", "arxiv", "doi", "title"):
        seen = [str(p[field]).lower() for p in papers if p[field]]
        bad += [f"same {field} twice: {u}" for u in sorted({u for u in seen if seen.count(u) > 1})]
    for p in papers:
        name = p["key"]
        for field in ("title", "authors", "year", "venue", "question", "did", "found", "for_us"):
            if not p[field]:
                bad.append(f"{name}: {field} is empty")
        if not str(p["consensus"] or "https://consensus.app/papers/").startswith(
            "https://consensus.app/papers/"
        ):
            bad.append(f"{name}: the Consensus link is wrong")
        if not (p["consensus"] or p["arxiv"] or p["doi"] or p.get("url")):
            bad.append(f"{name}: no link to the paper")
        if p["arxiv"] and not re.fullmatch(r"\d{4}\.\d{4,5}", p["arxiv"]):
            bad.append(f"{name}: the arXiv number is wrong")
        if not p["areas"] or not set(p["tests"]) <= {"1", "2", "3"}:
            bad.append(f"{name}: wrong value in areas or tests")
        if p["read"] not in READ or p["level"] not in LEVELS or not set(p["areas"]) <= set(AREAS):
            bad.append(f"{name}: wrong value in read, level or areas")
    return bad


def wanted(root: Path) -> dict[Path, str]:
    papers = load(root)
    folder = root / "docs/research"
    files = {
        folder / page: area_page(area, (folder / page).read_text(encoding="utf-8"), papers)
        for area, page in AREAS.items()
    }
    for path in folder.glob("*.md"):
        if path not in files and path.name != "all_papers.md":
            files[path] = expand(path.read_text(encoding="utf-8"), path.name, papers)
    files[folder / "all_papers.md"] = table(papers)
    files[root / "paper/refs.bib"] = bibtex(papers)
    return files


def out_of_date(root: Path) -> list[str]:
    papers = load(root)
    bad = problems(papers) + unknown_keys(root, papers)
    if bad:
        return bad
    return [
        f"{path.relative_to(root).as_posix()} is old. Run scripts/build_library.py"
        for path, text in wanted(root).items()
        if not path.exists() or path.read_text(encoding="utf-8") != text
    ]


if __name__ == "__main__":
    here = Path(__file__).parents[1]
    if found := problems(load(here)) + unknown_keys(here, load(here)):
        raise SystemExit("\n".join(found))
    for target, content in wanted(here).items():
        target.write_text(content, encoding="utf-8", newline="\n")
        print(target.relative_to(here).as_posix())
