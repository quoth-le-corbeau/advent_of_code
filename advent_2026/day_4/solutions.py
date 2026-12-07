from pathlib import Path
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as puzzle_input:
        return puzzle_input.read().strip().splitlines()


def _find_min_cycle_length(instruction: str) -> int:
    for pattern_length in range(1, len(instruction)):
        print(f"Checking pattern length: {pattern_length}")
        if _check_pattern(pattern_length, instruction):
            return pattern_length
    return len(instruction)


def _check_pattern(l: int, instruction: str) -> bool:
    offsets = len(instruction) // l
    check = False
    for o in range(offsets):
        if instruction[o] == "?":
            continue
        current = instruction[o]
        next_ = instruction[o + l]
        if current == next_:
            check = True
        else:
            check = False
            break
    return check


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
