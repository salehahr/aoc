from tools import parse_lines, print_ans, print_part


def find_start_point(numbers, arr_len: int) -> int:
    if arr_len > 1:
        start_arr = numbers[: -arr_len + 1]
    else:
        start_arr = numbers
    start_num = max(start_arr)
    return numbers.index(start_num)


@print_part
def solve(filepath: str, part: int = 1):
    lines = (tuple(map(int, l)) for l in parse_lines(filepath))
    n = 0
    num_batts = 2 if part == 1 else 12
    for line in lines:
        partial_array, nums = line, []
        for i in range(num_batts):
            rem_batts = num_batts - i
            start_idx = find_start_point(partial_array, rem_batts)
            start_num = partial_array[start_idx]
            nums.append(start_num)
            partial_array = partial_array[start_idx + 1 :]
        n += int("".join(map(str, nums)))

    if "short" in filepath:
        print_ans(n, correct_ans=357 if part == 1 else 3121910778619)
    else:
        print_ans(n, correct_ans=17301 if part == 1 else 172162399742349)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
