import copy
from pathlib import Path

import pytest

import build_library as lib

ROOT = Path(__file__).parents[1]
PAPERS = lib.load(ROOT)


def test_library_is_clean_and_up_to_date():
    assert lib.out_of_date(ROOT) == []


def test_key_becomes_a_link_to_the_right_page():
    here = lib.expand("see [@luo; @belinkov].", "1_held_or_used.md", PAPERS)
    assert here == (
        "see [Luo et al. (2026)](#luo), [Belinkov (2022)](3_probes_and_swaps.md#belinkov)."
    )
    assert lib.expand("write `[@luo]`", "1_held_or_used.md", PAPERS) == "write `[@luo]`"
    with pytest.raises(KeyError):
        lib.expand("[@nobody2020]", "1_held_or_used.md", PAPERS)


def test_running_it_twice_changes_nothing():
    for path, text in lib.wanted(ROOT).items():
        if path.suffix == ".md" and path.name in lib.AREAS.values():
            area = next(a for a, page in lib.AREAS.items() if page == path.name)
            assert lib.area_page(area, text, PAPERS) == text


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("found", "", "found is empty"),
        ("consensus", "https://example.com", "Consensus link is wrong"),
        ("arxiv", "arXiv:1", "arXiv number is wrong"),
        ("read", "all of it", "wrong value in read"),
    ],
)
def test_bad_record_is_caught(field, value, message):
    papers = copy.deepcopy(PAPERS[:3])
    papers[0][field] = value
    assert any(message in p for p in lib.problems(papers))


def test_same_paper_twice_is_caught():
    assert len(lib.problems([PAPERS[0], PAPERS[0]])) == 5


def test_bibtex_escapes_and_types():
    paper = {**PAPERS[0], "title": "A & B 50%", "venue": "ICML", "preprint": False}
    text = lib.bibtex([paper])
    assert r"A \& B 50\%" in text
    assert "@inproceedings{" in text
    assert "booktitle = {ICML}" in text
