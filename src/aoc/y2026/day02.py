"""Advent of Code 2026, day 2: https://adventofcode.com/2026/day/2"""

from itertools import pairwise

from aoc.inputs import get_input

COLORS = "roygbv"


def part1(text: str) -> int:
    stops = [COLORS.index(c) for c in "r" + text.strip()]
    # (b - a - 1) % 6 + 1 maps "same color" to 6 instead of 0.
    return sum((b - a - 1) % len(COLORS) + 1 for a, b in pairwise(stops))


def part2(text: str) -> int:
    raise NotImplementedError


if __name__ == "__main__":
    data = get_input(2026, 2)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
