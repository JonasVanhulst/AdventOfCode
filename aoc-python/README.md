# Advent of Code

    uv sync
    uv run aoc new 1          # creates src/aoc/y<year>/day01.py + empty input files
    uv run aoc run 1 -e       # example input
    uv run aoc run 1          # real puzzle input
    uv run aoc -y 2025 run 3 -p 2
    uv run pytest
    uv run ruff check . && uv run ruff format .
