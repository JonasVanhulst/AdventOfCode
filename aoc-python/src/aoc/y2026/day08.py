from math import isqrt

from aoc.io import Puzzle, dataclass


@dataclass
class PasswordData:
    seed: str = ""
    start_point: int = 0
    length: int = 0

    @property
    def get_password_length(self) -> int:
        return self.start_point + self.length

def parse_seed(line: str) -> str:
    _, seed = line.split(":")
    return seed.strip()

def parse_password_start(line: str) -> int:
    _, start = line.split(":")
    return int(start)

def parse_password_length(line: str)-> int:
    _, length = line.split(":")
    return int(length)

def save_seed(password: PasswordData, line: str) -> None:
    password.seed = parse_seed(line=line)

def save_password_start(password: PasswordData, line: str) -> None:
    password.start_point = parse_password_start(line=line)

def save_password_length(password: PasswordData, line: str) -> None:
    password.length = parse_password_length(line=line)

def save_password_data(password: PasswordData, lines: list[str]) -> None:
    for line in lines:
        if "Seed" in line:
            save_seed(password=password, line=line)
        if "start" in line:
            save_password_start(password=password, line=line)
        if "length" in line:
            save_password_length(password=password, line=line)

def create_password(password: PasswordData) -> str:
    seed: str = password.seed
    target: int = password.get_password_length
    step: int = 1

    while len(seed) < target:
        start = step - 1
        chunk = seed[start:start + step]
        seed += chunk[::-1]
        step += 1

    return seed

def letter_at(seed: str, pos: int) -> str:
    first_char: int = len(seed)
    if pos < first_char:
        return seed[pos]

    number = max(1, isqrt(2 * (pos - first_char)))
    while first_char + number * (number + 1) // 2 <= pos:
        number += 1
    while number > 1 and first_char + (number - 1) * number // 2 > pos:
        number -= 1

    while pos >= first_char:
        before = first_char + (number - 1) * number // 2
        offset = pos - before
        pos = 2 * number - 2 - offset
        if pos < first_char:
            break
        while number > 1 and first_char + (number - 1) * number // 2 > pos:
            number -= 1

    return seed[pos]


def part1(p: Puzzle) -> int | str:
    password_data: PasswordData = PasswordData()
    save_password_data(password=password_data, lines=p.lines())
    password: str = create_password(password=password_data)
    start: int = password_data.start_point - 1
    return password[start:start + password_data.length]


def part2(p: Puzzle) -> int | str:
    password_data: PasswordData = PasswordData()
    save_password_data(password=password_data, lines=p.lines())

    start: int = password_data.start_point + 100_000_000_000_000 - 1
    return "".join(
        letter_at(password_data.seed, start + i)
        for i in range(password_data.length)
    )
