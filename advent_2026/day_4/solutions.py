from pathlib import Path
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as puzzle_input:
        grid = [list(line) for line in puzzle_input.read().strip().splitlines()]


@timer
def part_one(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    grid = _parse_input(file_path=input_file_path)


@timer
def part_two(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
