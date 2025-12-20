import numpy as np

from tools import get_array, print_ans, print_part
from tools.generic_types import Coordinates, get_neighbours


def removable_rolls(rolls: set[Coordinates], h: int, w: int) -> set[Coordinates]:
    removable = set()
    for roll in rolls:
        neighbs = set(get_neighbours(roll, h, w, incl_diags=True)) & rolls
        if len(neighbs) < 4:
            removable.add(roll)
    return removable


@print_part
def solve(filepath: str, part: int = 1):
    grid = get_array(filepath)
    height, width = grid.shape
    rolls = {Coordinates(*x) for x in np.argwhere(grid == "@")}

    if part == 1:
        n_rolls = len(removable_rolls(rolls, height, width))
    else:
        n_rolls = 0
        while removable := removable_rolls(rolls, height, width):
            n_rolls += len(removable)
            rolls -= removable

    if "short" in filepath:
        print_ans(n_rolls, correct_ans=13 if part == 1 else 43)
    else:
        print_ans(n_rolls, correct_ans=1518 if part == 1 else 8665)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
