from math import prod, sqrt
from typing import NamedTuple

from tools import parse_lines, print_ans, print_part


class Coords3D(NamedTuple):
    x: int
    y: int
    z: int


def distance(c1: Coords3D, c2: Coords3D) -> float:
    return sqrt(abs(c1.x - c2.x) ** 2 + abs(c1.y - c2.y) ** 2 + abs(c1.z - c2.z) ** 2)


@print_part
def solve(filepath: str, part: int = 1):
    lines = [Coords3D(*map(int, line.split(","))) for line in parse_lines(filepath)]
    dist_dict = {}
    for i, c1 in enumerate(lines):
        for c2 in lines[i + 1 :]:
            dist_dict[(c1, c2)] = distance(c1, c2)
    dist_dict = {k: v for k, v in sorted(dist_dict.items(), key=lambda x: x[1])}

    if part == 1:
        n_pairs = 10 if "short" in filepath else 1000
    else:
        n_pairs = None

    # fmt: off
    circuits = [{x,} for x in lines]
    # fmt: on

    for c1, c2 in list(dist_dict.keys())[:n_pairs]:
        p1 = [c1 in x for x in circuits].index(True)
        p2 = [c2 in x for x in circuits].index(True)
        if p1 != p2:
            p1, p2 = max(p1, p2), min(p1, p2)
            circ1 = circuits.pop(p1)
            circuits[p2] |= circ1

            if len(circuits) == 1:
                n_prod = c1.x * c2.x
                break
    else:
        circuits = sorted([len(x) for x in circuits], reverse=True)
        n_prod = prod(circuits[:3])

    if "short" in filepath:
        print_ans(n_prod, correct_ans=40 if part == 1 else 25272)
    else:
        print_ans(n_prod, correct_ans=330786 if part == 1 else 3276581616)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
