# 🎄 Advent of Python 🎄

## Overview
This project contains solutions to the [Advent of Code](https://adventofcode.com/) challenges solved in Python.

It is a modernized version of my [previous repo](https://github.com/Loethor/adventofpython-old/). The 2023 solutions were migrated from there, and the project now uses:

- [uv](https://docs.astral.sh/uv/) for Python versions, dependencies and the virtual environment.
- Python 3.15.
- A `src/` package layout, so every year is importable as `aoc.y<year>`.
- [ruff](https://docs.astral.sh/ruff/) for linting and [pytest](https://docs.pytest.org/) for tests.

## Structure
- **`src/aoc/`**: The `aoc` package.
  - **`y<year>/`**: Solutions for that year, one module per day (`day01.py`, `day02.py`, ...).
  - **`inputs.py`**: Downloads puzzle inputs once and keeps them locally.
  - **`utils.py`**: Utility functions.
- **`tests/`**: Tests, one folder per year.
- **`inputs/`**: Puzzle inputs and examples (local only, not committed).

## Installation
1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Clone this repository.
3. Run `uv sync`. It installs Python 3.15 if needed, creates the virtual environment and installs the dependencies.

## Usage
Run a day's solution. It prints the answers for that day, downloading the input first if it isn't saved yet:

```
uv run python -m aoc.y2026.day01
```

Change the day in the module path to run another day. So far this works for 2026 days only. The 2023 modules can't be run directly yet.

Download an input without solving the day:

```
uv run python -m aoc.inputs 2026 1
```

Run the tests and the linter:

```
uv run pytest                              # all tests
uv run pytest tests/y2026/test_day01.py    # one day
uv run pytest -k part1                     # tests whose name contains "part1"
uv run ruff check
```

## Input
Following the [Advent of Code FAQ](https://adventofcode.com/about), puzzle inputs are not shared, so `inputs/` is ignored by git. Inputs live in `inputs/<year>/day<NN>.txt`.

`aoc.inputs` downloads each input once from adventofcode.com and reuses the saved file after that. It needs your session cookie, which you can find in your browser's developer tools under the cookies for adventofcode.com. Set it in one of these places, never inside the repo:

- the `AOC_SESSION` environment variable, or
- the file `~/.config/aoc/session`.

## Advent of Rust
You can also check my Rust implementation of 2022 Advent of Code [here](https://github.com/Loethor/adventofcode).

## License
This project is licensed under the [MIT License](LICENSE).
