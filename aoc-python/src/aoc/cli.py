"""CLI:  uv run aoc new 1 | uv run aoc run 1 [-e] [-p 1] [-y 2026]"""

from __future__ import annotations

import argparse
import importlib
import sys
import time
from datetime import date
from pathlib import Path

from aoc.io import Puzzle

ROOT: Path = Path(__file__).resolve().parents[2]

TEMPLATE = """\
from aoc.io import Puzzle


def part1(p: Puzzle) -> int | str:
    lines = p.lines()
    return 0


def part2(p: Puzzle) -> int | str:
    lines = p.lines()
    return 0
"""


def _paths(year: int, day: int) -> tuple[Path, Path, Path]:
    package: Path = ROOT / "src" / "aoc" / f"y{year}"
    return (
        package / f"day{day:02d}.py",
        ROOT / "inputs" / str(year) / f"day{day:02d}.txt",
        (ROOT / "inputs" / str(year) / f"day{day:02d}_example.txt"),
    )


def cmd_new(year: int, day: int) -> None:
    module, real, example = _paths(year, day)
    module.parent.mkdir(parents=True, exist_ok=True)
    (module.parent / "__init__.py").touch()
    real.parent.mkdir(parents=True, exist_ok=True)
    if module.exists():
        sys.exit(f"{module.relative_to(ROOT)} bestaat al")
    module.write_text(TEMPLATE)
    real.touch()
    example.touch()
    print(f"Made: {module.relative_to(ROOT)}")
    print(f"Paste the input in: {real.relative_to(ROOT)} (and example input in *_example.txt)")


def cmd_run(year: int, day: int, example: bool, part: int | None) -> None:
    _, real, ex = _paths(year, day)
    path = ex if example else real
    if not path.exists() or not path.read_text().strip():
        sys.exit(f"No input found or file is empty: {path.relative_to(ROOT)}")
    mod = importlib.import_module(f"aoc.y{year}.day{day:02d}")
    puzzle = Puzzle.from_file(path)
    label = "e.g" if example else "real input"
    print(f"== {year} dag {day} ({label}) ==")
    for n in (1, 2):
        if part not in (None, n):
            continue
        t = time.perf_counter()
        result = getattr(mod, f"part{n}")(puzzle)
        ms = (time.perf_counter() - t) * 1000
        print(f"part {n}: {result}   [{ms:.1f} ms]")


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc")
    parser.add_argument("-y", "--year", type=int, default=date.today().year)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_new = sub.add_parser("new", help="making new day")
    p_new.add_argument("day", type=int)

    p_run = sub.add_parser("run", help="executing day")
    p_run.add_argument("day", type=int)
    p_run.add_argument("-e", "--example", action="store_true", help="uses example input")
    p_run.add_argument("-p", "--part", type=int, choices=(1, 2))

    a = parser.parse_args()
    if a.cmd == "new":
        cmd_new(a.year, a.day)
    else:
        cmd_run(a.year, a.day, a.example, a.part)
