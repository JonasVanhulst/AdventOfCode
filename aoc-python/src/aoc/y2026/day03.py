from aoc.io import Point, Puzzle


def __get_trees(grid: dict[Point, str]) -> set[Point]:
    trees: set[Point] = set()

    for point, symbol in grid.items():
        if symbol == "#":
            trees.add(point)

    return trees


def __has_square(trees: set[Point], x: int, y: int, size: int) -> bool:
    bottom_left: tuple[int, int] = (x, y + size)
    bottom_right: tuple[int, int] = (x + size, y + size)

    return bottom_left in trees and bottom_right in trees


def calculate_squares(tree_set: set[Point], count: int = 0) -> int:
    for x, y in tree_set:
        for x2, y2 in tree_set:
            s = x2 - x
            if y2 == y and s > 0 and __has_square(trees=tree_set, x=x, y=y, size=s):
                count += 1
    return count


def calculate_all_squares(tree_set: set[Point], count: int = 0) -> int:
    for x1, y1 in tree_set:
        for x2, y2 in tree_set:
            if (x1, y1) == (x2, y2):
                continue
            dx, dy = x2 - x1, y2 - y1
            if (x2 - dy, y2 + dx) in tree_set and (x1 - dy, y1 + dx) in tree_set:
                count += 1
    return count


def part1(p: Puzzle) -> int | str:
    trees: set[Point] = __get_trees(grid=p.grid_dict())
    return calculate_squares(tree_set=trees)


def part2(p: Puzzle) -> int | str:
    trees: set[Point] = __get_trees(grid=p.grid_dict())
    return calculate_all_squares(tree_set=trees) // 4
