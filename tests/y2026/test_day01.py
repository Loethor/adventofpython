import pytest

from aoc.inputs import INPUTS_DIR
from aoc.y2026.day01 import part1, part2

# Paste the puzzle's example into this file (git-ignored, like all inputs).
EXAMPLE = INPUTS_DIR / "2026" / "example_day01.txt"

needs_example = pytest.mark.skipif(not EXAMPLE.is_file(), reason=f"missing {EXAMPLE.name}")


@needs_example
def test_part1_example():
    assert part1(EXAMPLE.read_text()) == 186276


@needs_example
def test_part2_example():
    assert part2(EXAMPLE.read_text()) == ...
