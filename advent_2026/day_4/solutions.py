from pathlib import Path
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[str]:
    with open(file_path, "r") as puzzle_input:
        return puzzle_input.read().strip().splitlines()


def _find_min_pattern_length(instruction: str) -> int:
    """Try out pattern lengths from 1 to len(instruction) and return the first one that works."""
    for pattern_length in range(1, len(instruction)):
        if _check_pattern(trial_length=pattern_length, instruction=instruction):
            # print(
            #    f"Found pattern length: {pattern_length} for instruction: {instruction}"
            # )
            # print("=========================")
            return pattern_length
    return len(instruction)


def _check_pattern(trial_length: int, instruction: str) -> bool:
    # split pattern into chunks of trial_length and add "?" to the end to make each chunk the same length
    chunks = [
        instruction[i : i + trial_length].ljust(trial_length, "?")
        for i in range(0, len(instruction), trial_length)
    ]
    # print(f"chunks: {chunks}")
    assert all([len(chunk) == trial_length for chunk in chunks])
    for i, chunk in enumerate(chunks):
        for j, other_chunk in enumerate(chunks[i + 1 :]):
            for x in range(trial_length):
                if (
                    chunk[x] != "?"
                    and other_chunk[x] != "?"
                    and chunk[x] != other_chunk[x]
                ):
                    return False

    return True


@timer
def part_one(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    total = 0
    instructions = _parse_input(file_path=input_file_path)
    # print(f"Instructions: {instructions}")
    for instruction in instructions:
        total += _find_min_pattern_length(instruction)
    return total


print("==== PART 1 ====")
part_one(file="eg")
part_one(file="input")


@timer
def part_two(file: str, day: int = 4, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    instructions = _parse_input(file_path=input_file_path)
    # print(f"Instructions: {instructions}")
    long_ting = "".join(instructions)
    # print(f"long_ting: {long_ting}")
    return _find_min_pattern_length(long_ting)


print("==== PART 2 ====")
part_two(file="eg2")
part_two(file="input")
