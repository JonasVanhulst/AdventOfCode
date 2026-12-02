"""General helper functions for puzzels to read their input files."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

Point = tuple[int, int]


@dataclass(frozen=True)
class Puzzle:
    raw: str

    @classmethod
    def from_file(cls, path: str | Path) -> Puzzle:
        return cls(Path(path).read_text().rstrip("\n"))

    # --- text ---
    def lines(self) -> list[str]:
        return self.raw.splitlines()

    def blocks(self) -> list[str]:
        """Blocks with empty line."""
        return self.raw.split("\n\n")

    def block_lines(self) -> list[list[str]]:
        return [b.splitlines() for b in self.blocks()]

    def split(self, sep: str | None = None) -> list[str]:
        return [s.strip() for s in self.raw.split(sep)]

    def split_lines(self, sep: str | None = None) -> list[list[str]]:
        return [line.split(sep) for line in self.lines()]

    # --- numbers ---
    def numbers(self) -> list[int]:
        return [int(x) for x in re.findall(r"-?\d+", self.raw)]

    def numbers_per_line(self) -> list[list[int]]:
        return [[int(x) for x in re.findall(r"-?\d+", ln)] for ln in self.lines()]

    def ints(self) -> list[int]:
        """One number per line."""
        return [int(x) for x in self.lines()]

    # --- regex ---
    def findall(self, pattern: str) -> list:
        return re.findall(pattern, self.raw)

    def findall_per_line(self, pattern: str) -> list[list]:
        return [re.findall(pattern, ln) for ln in self.lines()]

    # --- grids ---
    def grid(self) -> list[list[str]]:
        return [list(ln) for ln in self.lines()]

    def int_grid(self) -> list[list[int]]:
        return [[int(c) for c in ln] for ln in self.lines()]

    def grid_dict(self) -> dict[Point, str]:
        return {(r, c): ch for r, ln in enumerate(self.lines()) for c, ch in enumerate(ln)}

    def columns(self) -> list[str]:
        return ["".join(col) for col in zip(*self.lines())]


NEIGHBORS4: list[Point] = [(-1, 0), (0, 1), (1, 0), (0, -1)]
NEIGHBORS8: list[Point] = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]
