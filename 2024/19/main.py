from functools import cache
from typing import Iterable

from tools import parse_lines, print_ans, print_part


def next_patterns(design: str, patterns: tuple[str, ...]) -> Iterable[str]:
    return filter(lambda p: design.startswith(p), patterns)


@print_part
def solve(filepath: str, part: int = 1):
    patterns, _, *designs = parse_lines(filepath)
    patterns = tuple(patterns.split(", "))

    @cache
    def count_patterns(design: str) -> int:
        # https://www.reddit.com/r/adventofcode/comments/1hhlb8g/comment/m2s56mc/
        return design == '' or sum(count_patterns(design.removeprefix(pattern))
                                   for pattern in next_patterns(design, patterns))

    if part == 1:
        n = sum(bool(count_patterns(d)) for d in designs)
    else:
        n = sum(count_patterns(d) for d in designs)
    print_ans(n, correct_ans=353 if part == 1 else 880877787214477)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
