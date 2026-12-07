from pathlib import Path
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as puzzle_input:
        return puzzle_input.read().strip().splitlines()


def _find_min_cycle_length(instruction: str) -> int:
    max_pattern_length = len(instruction)
    for pattern_length in range(1, max_pattern_length):
        print(f"Checking pattern length: {pattern_length}")
        total_offsets = max_pattern_length // pattern_length
        print(f"Total offsets: {total_offsets}")
        # will be mod pattern_length
        check = True
        for idx in range(pattern_length):
            for offset in range(total_offsets):
                if (
                    instruction[(idx + (offset * pattern_length)) % pattern_length]
                    == "?"
                ):
                    continue
                if (
                    instruction[(idx + offset) % pattern_length]
                    != instruction[(idx + (offset * pattern_length)) % pattern_length]
                ):
                    check = False
                    break
            if check:
                return pattern_length
    raise ValueError("Invalid instruction")


@timer
def part_one(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    total = 0
    instructions = _parse_input(file_path=input_file_path)
    for instruction in instructions:
        total += _find_min_cycle_length(instruction)
    return total


print("==== PART 1 ====")
part_one(file="eg")
# part_one(file="input")


@timer
def part_two(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
