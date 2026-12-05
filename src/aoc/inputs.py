"""Download Advent of Code inputs once and keep them in inputs/<year>/.

The session cookie is read from the AOC_SESSION environment variable or from
~/.config/aoc/session: never from inside this repo.

Usage:
    uv run python -m aoc.inputs 2026 5      # download (if needed) and print a preview
"""

import os
import sys
import urllib.error
import urllib.request
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path

INPUTS_DIR = Path(__file__).resolve().parents[2] / "inputs"
USER_AGENT = "github.com/Loethor/adventofpython (input cache, one request per day)"
AOC_TZ = timezone(timedelta(hours=-5))  # puzzles unlock at midnight UTC-5 (06:00 in Berlin)
SESSION_FILE = Path.home() / ".config" / "aoc" / "session"

COOKIE_HELP = (
    "No Advent of Code session cookie found.\n"
    "Log in at https://adventofcode.com, open the developer tools (F12),\n"
    "go to Application/Storage > Cookies and copy the value of 'session'. Then either:\n"
    "  - set the AOC_SESSION environment variable, or\n"
    f"  - save it in {SESSION_FILE}"
)


class InputError(RuntimeError):
    """The input could not be read or downloaded."""


def input_path(year: int, day: int) -> Path:
    """inputs/2026/day05.txt"""
    return INPUTS_DIR / str(year) / f"day{day:02}.txt"


def is_unlocked(year: int, day: int, now: datetime | None = None) -> bool:
    """True once the day's puzzle has been released."""
    now = now or datetime.now(UTC)
    return now >= datetime(year, 12, day, tzinfo=AOC_TZ)


def read_session() -> str:
    """Read the cookie from AOC_SESSION, or from ~/.config/aoc/session."""
    if token := os.environ.get("AOC_SESSION", "").strip():
        return token
    if SESSION_FILE.is_file() and (token := SESSION_FILE.read_text().strip()):
        return token
    raise InputError(COOKIE_HELP)


def download(year: int, day: int) -> str:
    """Fetch the input from adventofcode.com. Never call this directly: use get_input."""
    url = f"https://adventofcode.com/{year}/day/{day}/input"
    req = urllib.request.Request(
        url,
        headers={"Cookie": f"session={read_session()}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.read().decode()
    except urllib.error.HTTPError as e:
        if e.code == 400:
            raise InputError("Bad or expired session cookie: copy a fresh one.") from e
        if e.code == 404:
            raise InputError(f"{year} day {day} is not available (yet?).") from e
        raise InputError(f"Download failed: HTTP {e.code} for {url}") from e


def get_input(year: int, day: int) -> str:
    """Return the saved input, downloading it first if it isn't there yet."""
    if not 1 <= day <= 25:
        raise ValueError(f"day must be between 1 and 25, got {day}")
    path = input_path(year, day)
    if path.is_file():
        return path.read_text()
    if not is_unlocked(year, day):
        raise InputError(f"{year} day {day} unlocks at {datetime(year, 12, day, tzinfo=AOC_TZ)}.")
    text = download(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return text


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python -m aoc.inputs <year> <day>")
    try:
        data = get_input(int(sys.argv[1]), int(sys.argv[2]))
    except InputError as e:
        sys.exit(str(e))
    lines = data.splitlines()
    print(f"{len(lines)} lines, saved to {input_path(int(sys.argv[1]), int(sys.argv[2]))}")
    print("\n".join(lines[:5]))
