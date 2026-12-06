from collections import defaultdict
from math import isqrt
from typing import Any, Literal

from aoc.io import Puzzle

MODE: Literal["TESTING", "SOLUTION"] = "SOLUTION"
ID: Literal["7", "2026"] = "7"

orientations: list[Any] = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]


def __get_target() -> dict[str, tuple[int, int]]:
    global ID
    if MODE == "TESTING":
        ID = "7"
        return {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    if MODE == "SOLUTION":
        ID = "2026"
        return {"1": (47, 30), "2": (29, 59), "3": (56, 35)}


def __calculate_y(dA: int, dB: int, n: int) -> int:
    return (dA + dB - (n - 1)) // 2


def __distance_between_lights(connected_lights: defaultdict[str, set[str]], key: str) -> dict[str, int]:
    dist: dict[str, int] = {key: 0}
    frontier: list[str] = [key]

    while frontier:
        new = []
        for light in frontier:
            for wired_light in connected_lights[light]:
                if wired_light not in dist:
                    dist[wired_light] = dist[light] + 1
                    new.append(wired_light)
        frontier = new

    return dist


def __add_connected_lights(lights: list[str]) -> defaultdict[str, set[str]]:
    connect_lights: defaultdict[str, set[str]] = defaultdict(set)
    for light in lights:
        _light, _rest = light.split("-")
        for other in _rest.split(","):
            connect_lights[_light].add(other)
            connect_lights[other].add(_light)

    return connect_lights


def __get_cordinates(positions: dict[str, tuple[int, int]]) -> int | str:
    targets: dict[str, tuple[int, int]] = __get_target()
    found: bool = False

    for orient in orientations:
        ox, oy = orient(*positions["1"])
        dx = targets["1"][0] - ox
        dy = targets["1"][1] - oy

        found = True
        for key in ("2", "3"):
            px, py = orient(*positions[key])
            if (px + dx, py + dy) != targets[key]:
                found = False

        if found:
            px, py = orient(*positions[ID])
            return f"{px + dx},{py + dy}"
    return 0


def part1(p: Puzzle) -> int | str:
    connected_lights: defaultdict[str, set[str]] = __add_connected_lights(lights=p.lines())
    corners: list[str] = [k for k in connected_lights if len(connected_lights[k]) == 2]
    lights: list[dict[str, int]] = [
        __distance_between_lights(connected_lights=connected_lights, key=corner) for corner in corners
    ]
    return min(connected_lights, key=lambda k: max(light[k] for light in lights))


def part2(p: Puzzle) -> int | str:
    connected_lights: defaultdict[str, set[str]] = __add_connected_lights(lights=p.lines())
    corners: list[str] = [k for k in connected_lights if len(connected_lights[k]) == 2]

    n = isqrt(len(connected_lights))
    lights = [__distance_between_lights(connected_lights=connected_lights, key=corner) for corner in corners]
    dist_A = lights[0]
    dist_B = lights[0]
    for corner in corners:
        if dist_A[corner] == n - 1:
            dist_B = lights[corners.index(corner)]
            break

    positions: dict[str, tuple[int, int]] = {}
    for light in connected_lights:
        y = __calculate_y(dA=dist_A[light], dB=dist_B[light], n=n)
        x = dist_A[light] - y
        positions[light] = (x, y)

    return __get_cordinates(positions=positions)
