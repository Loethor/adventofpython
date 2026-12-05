from datetime import datetime, timedelta, timezone

import pytest

from aoc import inputs

BERLIN = timezone(timedelta(hours=1))  # CET: Berlin has no DST in December


def test_locked_just_before_6am_berlin():
    now = datetime(2026, 12, 5, 5, 59, 59, tzinfo=BERLIN)
    assert not inputs.is_unlocked(2026, 5, now)


def test_unlocked_at_6am_berlin():
    now = datetime(2026, 12, 5, 6, 0, 0, tzinfo=BERLIN)
    assert inputs.is_unlocked(2026, 5, now)


def test_read_session_from_env(monkeypatch):
    monkeypatch.setenv("AOC_SESSION", "  abc123\n")
    assert inputs.read_session() == "abc123"


def test_read_session_from_file(monkeypatch, tmp_path):
    monkeypatch.delenv("AOC_SESSION", raising=False)
    session_file = tmp_path / "session"
    session_file.write_text("fromfile\n")
    monkeypatch.setattr(inputs, "SESSION_FILE", session_file)
    assert inputs.read_session() == "fromfile"


def test_read_session_missing(monkeypatch, tmp_path):
    monkeypatch.delenv("AOC_SESSION", raising=False)
    monkeypatch.setattr(inputs, "SESSION_FILE", tmp_path / "nope")
    with pytest.raises(inputs.InputError, match="AOC_SESSION"):
        inputs.read_session()


def test_cached_input_makes_no_request(monkeypatch, tmp_path):
    monkeypatch.setattr(inputs, "INPUTS_DIR", tmp_path)
    inputs.input_path(2026, 1).parent.mkdir()
    inputs.input_path(2026, 1).write_text("cached\n")
    monkeypatch.setattr(inputs, "download", lambda *a: pytest.fail("should not download"))
    assert inputs.get_input(2026, 1) == "cached\n"
