from aoc.io import Puzzle


def __get_buttons(button_input: str) -> list[str]:
    return button_input.replace("[", "").replace("]", "").split()


def __handle_press(button: str, setpoint: int = 0) -> int:
    if button.isdigit():
        return int(str(setpoint) + button) if setpoint != 0 else int(button)
    if button.startswith("*"):
        return setpoint * int(button[1:])
    if button.startswith("/"):
        return setpoint // int(button[1:])
    if "->" in button:
        first, second = button.split("->")
        return int(str(setpoint).replace(first, second))
    if button == "oct":
        return int(oct(setpoint)[2:])
    if button == "bksp":
        point_str: str = str(setpoint)
        return int(point_str[:-1]) if len(point_str) > 1 else 0

    return 0


def part1(p: Puzzle) -> int | str:
    buttons: list[str] = __get_buttons(button_input=p.raw)

    reached: set[int] = {0}
    frontier: set[int] = {0}

    for _ in range(3):
        new = set()
        for value in frontier:
            for button in buttons:
                new.add(__handle_press(button=button, setpoint=value))
        frontier = new
        reached |= new

    return sum(reached)


def part2(p: Puzzle) -> int | str:
    buttons: list[str] = __get_buttons(button_input=p.raw)
    result: int = 0

    reached: set[int] = {0}
    frontier: set[int] = {0}

    while frontier:
        new = set()
        for value in frontier:
            for button in buttons:
                result = __handle_press(button=button, setpoint=value)
                if result > 9999:
                    continue

                if result not in reached:
                    new.add(result)

        reached |= new
        frontier = new

    return sum(reached)
