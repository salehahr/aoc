import re
from itertools import zip_longest
from math import prod

from tools import parse_lines, print_ans, print_part


def operate_on(sequence, op):
    if op == "+":
        return sum(sequence)
    else:
        return prod(sequence)


@print_part
def solve(filepath: str, part: int = 1):
    lines = (line.rstrip() for line in parse_lines(filepath, strip=False))

    res = 0
    if part == 1:
        *numbers, operations = lines
        numbers = (map(int, re.findall(r"\d+", line)) for line in numbers)
        operations = re.findall(r"\S", operations)
        for i, sequence in enumerate(zip(*numbers)):
            res += operate_on(sequence, operations[i])
    else:
        operation, sequence = None, []
        for line in zip_longest(*lines, fillvalue=""):
            *number, new_operation = line
            if new_operation in ("+", "*"):
                operation = new_operation

            if number := "".join(d for d in number if d.isdigit()):
                sequence.append(int(number))
            else:
                res += operate_on(sequence, operation)
                sequence = []
        else:
            res += operate_on(sequence, operation)

    if "short" in filepath:
        print_ans(res, correct_ans=4277556 if part == 1 else 3263827)
    else:
        print_ans(res, correct_ans=5227286044585 if part == 1 else 10227753257799)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
