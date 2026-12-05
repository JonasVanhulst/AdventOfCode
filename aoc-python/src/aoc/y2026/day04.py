from aoc.io import Puzzle

BARCODE: list[str] = ["r", "o", "y", "g", "b", "v"]


def is_valid(barcode: str, k: int) -> bool:
    slot: int = 0
    existing: str | None = None
    seen: dict[int, str] = {}

    for index, item in enumerate(barcode):
        if item == "?":
            continue

        slot = index % k
        existing = seen.get(slot)

        if existing is not None and existing != item:
            return False

        seen[slot] = item

    return True


def shortest_pattern(barcode: str) -> int:
    k: int = 0
    for k in range(1, len(barcode) + 1):
        if is_valid(barcode=barcode, k=k):
            return k

    return 1


def combine_barcode(barcodes: list[str]):
    complete_barcode: str = ""
    for barcode in barcodes:
        complete_barcode += barcode.replace("\n", "")

    return complete_barcode


def part1(p: Puzzle) -> int | str:
    required_instructions: int = 0

    for line in p.lines():
        required_instructions += shortest_pattern(barcode=line)

    return required_instructions


def part2(p: Puzzle) -> int | str:
    barcode: str = combine_barcode(barcodes=p.lines())

    return shortest_pattern(barcode=barcode)
