import subprocess

import pytest

from hnu import cli


def test_demo_shows_both_toys_and_says_it_is_a_toy(capsys):
    assert cli.main(["demo"]) == 0
    out = capsys.readouterr().out
    assert out.isascii()
    assert "Walk A > B > C   legal next move: D" in out
    assert "Walk A > D > C   legal next move: B" in out
    assert out.count("legal move is D") == 2
    assert "proves nothing about real models" in out


def test_doctor_is_happy_on_a_ready_computer(capsys, monkeypatch):
    monkeypatch.setattr(cli, "_run", lambda *c: None if c[0] == "nvidia-smi" else "x")
    assert cli.main(["doctor"]) == 0
    out = capsys.readouterr().out
    assert out.isascii()
    assert "you do not need one" in out


def test_doctor_tells_what_to_fix(capsys, monkeypatch):
    monkeypatch.setattr(cli, "_run", lambda *c: None)
    assert cli.main(["doctor"]) == 1
    assert "git-scm.com" in capsys.readouterr().out


def test_missing_program_is_not_a_crash():
    assert cli._run("this-program-does-not-exist-hnu") is None


def test_a_command_is_needed():
    with pytest.raises(SystemExit):
        cli.main([])


@pytest.mark.parametrize(("code", "word"), [(0, "Ready to push"), (1, "Fix first")])
def test_check_reports_the_outcome(capsys, monkeypatch, code, word):
    done = subprocess.CompletedProcess([], code, "", "")
    monkeypatch.setattr(cli.subprocess, "run", lambda *a, **k: done)
    assert cli.main(["check"]) == code
    assert word in capsys.readouterr().out
