from aoc.io import Puzzle


def __find_digits(line: str) -> list[int]:
    res: list[int] = []
    for number in line.replace(",", " ").split():
        try:
            res.append(int(number))
        except ValueError:
            continue
    return res


def __handle_fixed_position(line: str, positions: dict[str, tuple[int, int]]) -> None:
    first, second = __find_digits(line=line)
    node_id: str = line.split()[0]
    positions[node_id] = (first, second)


def __handle_from_position(line: str, positions: dict[str, tuple[int, int]], pending_lines: list[str]) -> None:
    words: list[str] = line.split()
    base_id: str = words[0]
    target_id: str = words[-1]
    first, second = __find_digits(line=line)

    if target_id not in positions:
        # print("Saving line for later:", line)
        pending_lines.append(line)
        return

    first_target, second_target = positions[target_id]
    positions[base_id] = (first_target + first, second_target + second)


def __handle_between_position(line: str, positions: dict[str, tuple[int, int]], pending_lines: list[str]):
    words: list[str] = line.split()
    base_id: str = words[0]
    and_index: int = words.index("and")

    if words[and_index - 1] not in positions or words[and_index + 1] not in positions:
        # print("Saving line for later:", line)
        pending_lines.append(line)
        return

    pos_1_first, pos_1_second = positions[words[and_index - 1]]
    pos_2_first, pos_2_second = positions[words[and_index + 1]]

    pos_1 = (pos_1_first + pos_2_first) // 2
    pos_2 = (pos_1_second + pos_2_second) // 2

    positions[base_id] = (pos_1, pos_2)


def __process_line(line: str, positions: dict[str, tuple[int, int]], pending_list: list[str]) -> None:
    words: list[str] = line.split()

    if "at" in words:
        __handle_fixed_position(line=line, positions=positions)
    elif "from" in words:
        __handle_from_position(line=line, positions=positions, pending_lines=pending_list)
    elif "between" in words:
        __handle_between_position(line=line, positions=positions, pending_lines=pending_list)


def part1(p: Puzzle) -> int | str:
    positions: dict[str, tuple[int, int]] = {}
    pending: list[str] = []

    for line in p.lines():
        if not line.strip():
            continue

        __process_line(line=line, positions=positions, pending_list=pending)

        if "SHOVEL" in positions:
            x, y = positions["SHOVEL"]
            return f"{x},{y}"

    while len(pending) > 0:
        still_pending: list[str] = []

        for line in pending:
            __process_line(line=line, positions=positions, pending_list=pending)

            if "SHOVEL" in positions:
                x, y = positions["SHOVEL"]
                return f"{x},{y}"

        if len(still_pending) == len(pending):
            print("Warning: unable to solve:", still_pending)
            break

        pending = still_pending

    print(positions)
    return "SHOVEL could not be found"


def part2(p: Puzzle) -> int | str:
    lines = p.lines()
    return 0
