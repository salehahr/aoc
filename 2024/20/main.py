from functools import cache
from typing import Callable

import numpy as np

from tools import get_array, manhattan_distance, print_ans, print_part
from tools.generic_types import Coordinates, get_neighbours


def get_shortest_path(
    start: Coordinates, end: Coordinates, next_nodes: Callable
) -> list[Coordinates]:
    nodes: list[Coordinates] = [start]
    seen: set[Coordinates] = set()
    prevs: dict[Coordinates, Coordinates] = {start: None}

    while nodes:
        node = nodes.pop()
        seen.add(node)
        if node == end:
            break
        neighbours = next_nodes(node) - seen
        nodes += list(neighbours)
        prevs.update({n: node for n in neighbours})

    path = [end]
    while prev_node := prevs[path[-1]]:
        path.append(prev_node)
    path.reverse()

    return path


@cache
def _cols(n_cols: int) -> range:
    low = n_cols // 2
    return range(-1 * low, low + 1)


@print_part
def solve(filepath: str, part: int = 1):
    map_ = get_array(filepath)
    walls = set(Coordinates(*rc) for rc in np.argwhere(map_ == "#"))

    def _get_neighbours_on_path(node: Coordinates) -> set[Coordinates]:
        return set(get_neighbours(node, *map_.shape)) - walls

    def _get_neighbours_in_radius(node: Coordinates, radius: int) -> set[Coordinates]:
        rows = map(lambda rr: int(rr - radius), range(radius * 2 + 1))
        rows_ncols = {row: int(-2 * abs(row) + (2 * radius) + 1) for row in rows}
        rcs = {
            Coordinates(row + node.r, col + node.c)
            for row, ncol in rows_ncols.items()
            for col in _cols(ncol)
        }
        rcs.remove(node)
        return rcs

    start = Coordinates(*np.argwhere(map_ == "S")[0])
    end = Coordinates(*np.argwhere(map_ == "E")[0])

    path = get_shortest_path(start, end, next_nodes=_get_neighbours_on_path)
    path_coords = set(path)
    distances = {p: path.index(p) for p in path}

    @cache
    def _steps_saved(start_: Coordinates, end_: Coordinates) -> int:
        diff = distances[end_] - distances[start_]
        cheat_length = manhattan_distance(*start_, *end_)
        steps_saved = int(diff - cheat_length)
        return max(0, steps_saved)

    n_cheats = 0
    max_cheat_length = 2 if part == 1 else 20
    for i, cheat_start in enumerate(path):
        prevs = set(path[:i])
        cheat_ends = (
            _get_neighbours_in_radius(cheat_start, radius=max_cheat_length)
            & path_coords - prevs
        )
        saved = map(lambda cheat_end: _steps_saved(cheat_start, cheat_end), cheat_ends)
        n_cheats += sum(s >= 100 for s in saved)

    print_ans(n_cheats, correct_ans=1375 if part == 1 else 983054)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
