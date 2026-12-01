from collections import Counter
from math import prod

from aoc.io import Puzzle


def most_frequent(list: list[int], elements: int = 1) -> list[tuple[int, int]]:
    occurence_count: Counter[int] = Counter(list)
    return occurence_count.most_common(n=elements)


def least_frequent(list: list[int], elements: int = 1) -> list[tuple[int, int]]:
    occurence_count: Counter[int] = Counter(list)
    return occurence_count.most_common()[: -elements - 1 : -1]


def part1(p: Puzzle) -> int | str:
    frequencies: list[tuple[int, int]] = most_frequent(list=p.ints(), elements=3)
    result: list[int] = [num for num, _ in frequencies]
    return prod(result)


def part2(p: Puzzle) -> int | str:
    frequencies: list[tuple[int, int]] = least_frequent(list=p.ints(), elements=3)
    result: list[int] = [num for num, _ in frequencies]
    return prod(result)
