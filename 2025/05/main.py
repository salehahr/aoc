from tools import parse_lines, print_ans, print_part, range_ops


@print_part
def solve(filepath: str, part: int = 1):
    lines = parse_lines(filepath)
    sep_index = lines.index("")
    fresh_ranges = (tuple(map(int, l.split("-"))) for l in lines[:sep_index])
    fresh_ranges = [range(x[0], x[1] + 1) for x in fresh_ranges]
    range_ops.collapse(fresh_ranges)

    n_fresh = 0
    if part == 1:
        for ingredient in map(int, lines[sep_index + 1 :]):
            n_fresh += any(ingredient in r for r in fresh_ranges)
    else:
        n_fresh = sum(r.stop - r.start for r in fresh_ranges)

    if "short" in filepath:
        print_ans(n_fresh, correct_ans=3 if part == 1 else 14)
    else:
        print_ans(n_fresh, correct_ans=756 if part == 1 else 355555479253787)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
