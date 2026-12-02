from collections import Counter
from pathlib import Path
from reusables import timer, INPUT_PATH

_ORDER = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def _parse_input(file_path: Path) -> str:
    with open(file_path, "r") as puzzle_input:
        return puzzle_input.read().strip()


@timer
def part_one(file: str, day: int = 2, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    program = _parse_input(file_path=input_file_path)
    print(f"Program: {program}")
    total = 0
    current = "r"
    for p in program:
        d = (_ORDER[p] - _ORDER[current]) % 6
        d = 6 if d == 0 else d
        total += d
        current = p
    return total


part_one(file="eg")
part_one(file="eg2")
part_one(file="eg3")
part_one(file="input")


@timer
def part_two(file: str, day: int = 2, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    program = _parse_input(file_path=input_file_path)
    program_counter = Counter(program)
    seen = list()
    total = 0
    current = "r"
    i = 0
    while i < len(program):
        left_p = program_counter[current] - seen.count(current)
        if left_p == 0:
            current = program[i]
        seen.append(current)
        order_list = list(_ORDER.keys())
        idx = order_list.index(current)
        priority_order = order_list[idx + 1 :] + order_list[: idx + 1]
        priority_order = priority_order[::-1]
        for po in priority_order:
            if po not in program:
                continue
            left = program_counter[po] - seen.count(po)
            if left > 0:
                d = (priority_order.index(current) - priority_order.index(po)) % 6
                d = 6 if d == 0 else d
                total += d
                current = po
                break
            else:
                continue
        i += 1

    return total + 6


part_two(file="eg4")
part_two(file="input")
