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
    pairs_a = set(combinations(sorted(set_a), 2))
    pairs_b = set(combinations(sorted(set_b), 2))
    shared_pairs = pairs_a & pairs_b
    return sum(1 for x1, x2 in shared_pairs if x2 - x1 == row_diff)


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


# part_one(file="eg")
# part_one(file="eg2")
# part_one(file="eg3")
# part_one(file="eg4")
# part_one(file="input")


def _look_for_bottom_corners(
    top_left: tuple[int, int], top_right: tuple[int, int], grid: list[list[str]]
) -> int:
    if top_right == top_left:
        return 0
    lr, lc = top_left
    rr, rc = top_right
    # get the relationship between top_l and top_r and look for the other two
    l_to_r_vector = (rr - lr, rc - lc)
    bottom_left = (lr + l_to_r_vector[1], lc - l_to_r_vector[0])
    bottom_right = (rr + l_to_r_vector[1], rc - l_to_r_vector[0])
    blr, blc = bottom_left
    brr, brc = bottom_right
    if blr < 0 or blc < 0 or brr < 0 or brc < 0:
        return 0
    try:
        if grid[blr][blc] == "#" and grid[brr][brc] == "#":
            return 1
    except Exception:
        pass
    return 0


def _iter_subgrid(grid: list[list[str]], r: int, c: int):
    total_rows = len(grid)
    total_cols = len(grid[0]) if total_rows else 0

    start_r = r
    start_c = c + 1

    if start_r < 0 or start_c < 0 or start_r >= total_rows or start_c >= total_cols:
        return

    for nr in range(start_r, total_rows):
        for nc in range(start_c, total_cols):
            yield nr, nc


def _look_for_squares(top_left: tuple[int, int], grid: list[list[str]]) -> int:
    r, c = top_left
    count = 0
    for sub_grid_point in _iter_subgrid(grid, r, c):
        sr, sc = sub_grid_point
        if grid[sr][sc] == "#":
            count += _look_for_bottom_corners(
                top_left=top_left, top_right=(sr, sc), grid=grid
            )
        else:
            continue
    return count


@timer
def part_two(file: str, day: int = 3, year: int = 2026) -> int:
    input_file_path: Path = Path(__file__).resolve().parents[2] / INPUT_PATH.format(
        year=year, day=day, file=file
    )
    grid = _parse_input(file_path=input_file_path)
    print(f"{grid=}")
    # part one:
    # loop through each row left to right stop at #
    # iterate over a subgrid that contains the rest of the current row
    # omits the first column for the remaining rows
    # find a top right corner then perform rotation translations and check the bottom corner positions
    count = 0
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == "#":
                count += _look_for_squares(top_left=(r, c), grid=grid)

    return count


print("==== PART 2 ====")
part_two(file="eg5")
part_two(file="eg6")
part_two(file="input")
