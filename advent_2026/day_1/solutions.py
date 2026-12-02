from pathlib import Path
from collections import Counter
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[int]:
    with open(file_path, "r") as puzzle_input:
        return list(map(int, puzzle_input.read().strip().splitlines()))


@timer
def part_one(file: str, day: int = 1, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    ids = Counter(_parse_input(file_path=input_file_path))
    top_three = ids.most_common()[:3]
    result = 1
    for val, count in top_three:
        result *= val

    return result


part_one(file="eg")
part_one(file="input")


@timer
def part_two(file: str, day: int = 1, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    ids = Counter(_parse_input(file_path=input_file_path))
    top_three = ids.most_common()[-3:]
    result = 1
    for val, count in top_three:
        result *= val

    return result


part_two(file="eg")
part_two(file="input")
