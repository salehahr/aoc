from functools import cache

import numpy as np

from tools import flatten, get_array, print_ans, print_part
from tools.generic_types import Coordinates, Direction


@print_part
def solve(filepath: str, part: int = 1):
    grid = get_array(filepath)
    height, width = grid.shape
    start = Coordinates(*np.argwhere(grid == "S")[0])
    splitters = set(Coordinates(*rc) for rc in np.argwhere(grid == "^"))

    @cache
    def split_beams(obstacle_c: Coordinates) -> list[Coordinates]:
        coords = (obstacle_c + x for x in (Direction.LEFT, Direction.RIGHT))
        return [c for c in coords if 0 <= c.c <= width]

    def propagate(prev_rcs: set[Coordinates], current_row: int) -> tuple:
        propagated = set(Coordinates(current_row, x.c) for x in prev_rcs)

        obstacles = propagated & splitters
        current_rcs = propagated - splitters

        current_rcs |= set(flatten(map(lambda o: split_beams(o), obstacles)))
        # current_rcs |= set(Coordinates(current_row, c) for c in next_cols)

        return current_rcs, obstacles

    @cache
    def get_n_paths(start_rc: Coordinates):
        below = start_rc + Direction.DOWN
        if below in splitters:
            next_rcs = split_beams(below)
            return sum(get_n_paths(s) for s in next_rcs)
        elif below.r == height:
            return 1
        else:
            return get_n_paths(below)

    if part == 1:
        rcs, n_split = {start}, 0
        for r, row in enumerate(grid):
            rcs, obs = propagate(rcs, r)
            n_split += len(obs)
    else:
        n_split = get_n_paths(start)

    if "short" in filepath:
        print_ans(n_split, correct_ans=21 if part == 1 else 40)
    else:
        print_ans(n_split, correct_ans=1635 if part == 1 else 58097428661390)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
