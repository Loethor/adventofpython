"""Advent of Code 2026, day 1: https://adventofcode.com/2026/day/1"""

import math
from collections import Counter

from aoc.inputs import get_input


def part1(text: str) -> int:
    counts = Counter(int(line) for line in text.split())
    return math.prod(id_ for id_, _ in counts.most_common(3))


def part2(text: str) -> int:
    counts = Counter(int(line) for line in text.split())
    print(counts.most_common())
    return math.prod(id_ for id_, _ in counts.most_common()[-3:])


if __name__ == "__main__":
    data = get_input(2026, 1)
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
