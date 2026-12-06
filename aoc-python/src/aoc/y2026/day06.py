from collections import defaultdict

from aoc.io import Puzzle


def _distance_between_lights(connected_lights: defaultdict[str, set[str]], key: str) -> dict[str, int]:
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


def part1(p: Puzzle) -> int | str:
    connected_lights: defaultdict[str, set[str]] = __add_connected_lights(lights=p.lines())
    corners: list[str] = [k for k in connected_lights if len(connected_lights[k]) == 2]
    lights: list[dict[str, int]] = [_distance_between_lights(connected_lights=connected_lights, key=corner) for corner in corners]
    return min(connected_lights, key=lambda k: max(light[k] for light in lights))


def part2(p: Puzzle) -> int | str:
    # lines = p.lines()
    return 0
