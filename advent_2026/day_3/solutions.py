from collections import defaultdict
from itertools import combinations
from pathlib import Path
from reusables import timer, INPUT_PATH


def _parse_input(file_path: Path) -> list[list[str]]:
    with open(file_path, "r") as puzzle_input:
        grid = [list(line) for line in puzzle_input.read().strip().splitlines()]
        row_len = len(grid[0])
        for row in grid:
            assert len(row) == row_len

    return grid


def _count_squares(set_a, set_b, row_diff: int) -> int:
    target_diff = abs(row_diff)

    pairs_a = set(combinations(sorted(set_a), 2))
    pairs_b = set(combinations(sorted(set_b), 2))

    shared_pairs = pairs_a & pairs_b
    return sum(1 for x1, x2 in shared_pairs if x2 - x1 == target_diff)


@timer
def part_one(file: str, day: int = 3, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    grid = _parse_input(file_path=input_file_path)
    print(f"{grid=}")
    # if any row has two trees in the same position as any other row with the same distance apart, a square is formed.
    tree_map = defaultdict(set)
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == "#":
                tree_map[r].add(c)
    print(f"{tree_map=}")
    count = 0
    for row, tree_coords in tree_map.items():
        for r, tc in tree_map.items():
            if r > row:
                count += _count_squares(tree_coords, tc, abs(row - r))

    return count


part_one(file="eg")
part_one(file="eg2")
part_one(file="eg3")
part_one(file="eg4")
part_one(file="input")


@timer
def part_two(file: str, day: int = 3, year: int = 2026):
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    grid = _parse_input(file_path=input_file_path)


# part_two(file="eg4")
# part_two(file="input")
