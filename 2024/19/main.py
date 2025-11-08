import re
from functools import cache

from tools import parse_lines, print_ans, print_part


@cache
def get_usable_patterns(available_patterns: tuple[str, ...], design: str):
    usable_patterns = filter(
        lambda p: re.search(p, design) is not None, available_patterns
    )
    return list(usable_patterns)


def check_design(available_patterns: tuple[str, ...], design: str) -> bool:
    patterns = get_usable_patterns(available_patterns, design)
    letters = set(design)
    if not (all_letters_ok := all(any(l in p for p in patterns) for l in letters)):
        return all_letters_ok

    success = False

    for pattern in patterns:
        splits = (pd for pd in design.split(pattern) if pd)
        if success := all(check_design(tuple(patterns), split) for split in splits):
            break

    return success


@print_part
def solve(filepath: str, part: int = 1):
    available_patterns, _, *designs = parse_lines(filepath)
    available_patterns = available_patterns.split(", ")
    n_lens = sorted(list(set(map(len, available_patterns))))
    patterns_by_length = {n: [] for n in n_lens}
    for pattern in available_patterns:
        patterns_by_length[len(pattern)].append(pattern)
    for k, v in patterns_by_length.items():
        prev_patterns = sorted(
            pat for prev_lvl in range(1, k) for pat in patterns_by_length[prev_lvl]
        )
        patterns_by_length[k] = [
            vv for vv in v if not check_design(tuple(prev_patterns), vv)
        ]
        print(k, patterns_by_length[k])
    available_patterns = [vv for v in patterns_by_length.values() for vv in v]
    # assert False, available_patterns

    available_patterns.sort()
    available_patterns = tuple(available_patterns)
    print(available_patterns)

    n = 0
    for pattern in designs:
        ok = check_design(available_patterns, pattern)
        if ok:
            n += 1
            print(pattern, ok)

    print_ans(n, correct_ans=353 if part == 1 else 87596249540359)


if __name__ == "__main__":
    FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    # solve(FILEPATH, part=2)
