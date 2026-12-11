from aoc.io import Puzzle, dataclass


@dataclass
class Accumulator:
    value: int = 2026


@dataclass
class Task:
    first: str = ""
    sign: str = ""
    second: str = ""
    has_condition: bool = False
    comparison: str = ""
    limit: int = 0


def parse_task(line: str) -> Task:
    parts: list[str] = line.split()
    task: Task = Task(first=parts[2], sign=parts[3], second=parts[4])

    if "if" in parts:
        task.has_condition = True
        task.comparison = parts[7]
        task.limit = int(parts[8])

    return task


def get_value(token: str, accumulator: Accumulator) -> int:
    return accumulator.value if token == "acc" else int(token)


def condition_is_met(task: Task, accumulator: Accumulator) -> bool:
    if not task.has_condition:
        return True

    match task.comparison:
        case ">":
            return accumulator.value > task.limit
        case "<":
            return accumulator.value < task.limit

    raise ValueError(f"Unknown comparison: {task.comparison}")


def solve_task(task: Task, accumulator: Accumulator):
    if not condition_is_met(task=task, accumulator=accumulator):
        return

    first: int = get_value(token=task.first, accumulator=accumulator)
    second: int = get_value(token=task.second, accumulator=accumulator)

    match task.sign:
        case "+":
            accumulator.value = first + second
        case "-":
            accumulator.value = first - second
        case _:
            raise ValueError(f"Unknown sign: {task.sign}")


def part1(p: Puzzle) -> int | str:
    accumulator: Accumulator = Accumulator()

    for line in p.lines():
        task = parse_task(line=line)
        solve_task(task=task, accumulator=accumulator)

    return accumulator.value


def part2(p: Puzzle) -> int | str:
    lines = p.lines()
    return 0
