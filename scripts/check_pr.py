"""Checks the text of a pull request. CI gives the text in PR_BODY and PR_DRAFT."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ISSUE = re.compile(
    r"\b(close[sd]?|fix(es|ed)?|resolve[sd]?|part of):?\s+(#|https://github\.com/\S+/issues/)\d+",
    re.IGNORECASE,
)
NO_ISSUE = re.compile(r"^no issue:\s*[^<\s].{2,}", re.IGNORECASE | re.MULTILINE)
BOX = re.compile(r"^\s*[-*] \[( |x)\] *(.*?)\s*$", re.IGNORECASE | re.MULTILINE)


def problems(body: str, draft: bool, template: str = "") -> list[str]:
    text = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    out = []
    if not (ISSUE.search(text) or NO_ISSUE.search(text)):
        out.append(
            "Write 'Closes #12' or 'Part of #12'. For a tiny change write 'No issue: <why>'."
        )
    author_part = text.split("## For the reviewer")[0]
    boxes = BOX.findall(author_part)
    here = {text for _, text in boxes}
    needed = [text for _, text in BOX.findall(template.split("## For the reviewer")[0])]
    out += [f"This box was removed: {text}" for text in needed if text not in here]
    if template and not draft and not re.search(r"\*\*AI help:\*\*\s*[^\s#]", author_part):
        out.append("Write after 'AI help:' what an AI helper did, or 'nothing'.")
    if not boxes:
        out.append("The checklist is missing. Please keep the boxes from the template.")
    if not draft:
        out += [f"Not ticked: {text or '(empty box)'}" for tick, text in boxes if tick == " "]
    return out


if __name__ == "__main__":
    form = Path(__file__).parents[1] / ".github/pull_request_template.md"
    found = problems(
        os.environ.get("PR_BODY", ""),
        os.environ.get("PR_DRAFT") == "true",
        form.read_text(encoding="utf-8"),
    )
    if found:
        sys.exit("\n".join(["This pull request text is not ready:", *(f"- {p}" for p in found)]))
    print("Pull request text is fine.")
