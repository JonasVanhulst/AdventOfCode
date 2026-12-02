from collections import Counter

from aoc.io import Puzzle

WAYPOINT_PATTERN: str = "roygbv"


def calculate_distance(target: int, current: int) -> int:
    return (((target - current) - 1) % 6) + 1


def pick_furthest(supply: Counter[str], current: int) -> str:
    best_color: str = ""
    best_distance: int = 0
    distance: int = 0

    for color in supply:
        if supply[color] == 0:
            continue

        distance = calculate_distance(target=WAYPOINT_PATTERN.index(color), current=current)
        if distance > best_distance:
            best_distance = distance
            best_color = color

    return best_color


def part1(p: Puzzle) -> int | str:
    current: int = 0
    total: int = 0

    for char in p.raw.strip():
        target_waypoint: int = WAYPOINT_PATTERN.index(char)
        total += calculate_distance(target=target_waypoint, current=current)
        current = target_waypoint

    return total


def part2(p: Puzzle) -> int | str:
    supply: Counter[str] = Counter(p.raw.strip())
    current: int = 0
    total: int = 0
    target_waypoint: int = 0

    while supply.total() > 0:
        char = pick_furthest(supply=supply, current=current)
        target_waypoint = WAYPOINT_PATTERN.index(char)
        total += calculate_distance(target=target_waypoint, current=current)
        current = target_waypoint
        supply[char] -= 1

    return total
