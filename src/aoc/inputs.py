"""Download Advent of Code inputs once and keep them in inputs/<year>/.

The session cookie is read from the AOC_SESSION environment variable or from
~/.config/aoc/session: never from inside this repo.
"""

import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

INPUTS_DIR = Path(__file__).resolve().parents[2] / "inputs"
USER_AGENT = "github.com/Loethor/adventofpython by <your email>"
AOC_TZ = timezone(timedelta(hours=-5))  # puzzles unlock at midnight UTC-5 (06:00 in Berlin)
SESSION_FILE = Path.home() / ".config" / "aoc" / "session"


def input_path(year: int, day: int) -> Path:
    """inputs/2026/day05.txt"""
    # Hint: Path objects join with `/`; f"{day:02}" pads to two digits.
    raise NotImplementedError


def is_unlocked(year: int, day: int, now: datetime | None = None) -> bool:
    """True once the day's puzzle has been released."""
    # Hint: compare timezone-aware datetimes. `now` lets tests inject a fixed time.
    raise NotImplementedError


def read_session() -> str:
    """Read the cookie from AOC_SESSION, or from ~/.config/aoc/session."""
    # Hint: os.environ.get(...), fall back to SESSION_FILE, .strip() the value.
    # If neither exists, raise an error explaining how to set the cookie.
    raise NotImplementedError


def download(year: int, day: int) -> str:
    """Fetch the input from adventofcode.com. Never call this directly."""
    # Hint: https://adventofcode.com/{year}/day/{day}/input
    # urllib.request.Request with "Cookie: session=..." and "User-Agent" headers.
    # `with urllib.request.urlopen(req, timeout=10)`, then .decode().
    # Catch HTTPError: 400 -> bad/expired cookie, 404 -> puzzle not out yet.
    raise NotImplementedError


def get_input(year: int, day: int) -> str:
    """Return the saved input, downloading it first if it isn't there yet."""
    # Hint: if the file exists, return it (no request). Otherwise check is_unlocked,
    # download, mkdir(parents=True, exist_ok=True), write_text. Save it unmodified.
    raise NotImplementedError
