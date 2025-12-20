import re

from tools import parse_lines, print_ans, print_part


@print_part
def solve(filepath: str, part: int = 1):
    pos, n_items, n = 50, 100, 0
    lines = (re.search(r"([LR])(\d+)", line).groups() for line in parse_lines(filepath))
    directions, displacements = zip(*lines)
    displacements = map(int, displacements)

    for direction, displacement in zip(directions, displacements):
        if part == 2 and displacement > n_items:
            n += displacement // n_items
            displacement = displacement % n_items

        start_pos = pos
        if direction == "L":
            pos -= displacement
        else:
            pos += displacement
        modded = pos % n_items

        if part == 2 and pos != modded and start_pos != 0:
            n += 1
        else:
            n += modded == 0

        pos = modded

    print_ans(n, correct_ans=1031 if part == 1 else 5831)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
