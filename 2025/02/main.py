from functools import cache

from tools import parse_lines, print_ans, print_part


@cache
def num_len(x: int) -> int:
    return len(str(x))


@cache
def len_not_divisible_by_n(x: int, n: int) -> bool:
    n_len = num_len(x)
    return bool(n_len % n)


@cache
def len_too_short(x: int, part_len: int) -> bool:
    n_len = num_len(x)
    return n_len < part_len * 2


@cache
def get_next_higher_digit(x: int) -> int:
    return int(eval(f"1e{num_len(x)}"))


def create_invalid_seq(
    current_num: int, min_val: int, max_val: int, part_len: int
) -> int | None:
    while len_not_divisible_by_n(current_num, part_len) or len_too_short(
        current_num, part_len
    ):
        current_num = get_next_higher_digit(current_num)
        if current_num > max_val:
            return None

    n_seqs = num_len(current_num) // part_len
    seq_part = str(current_num)[:part_len]
    seq = int(seq_part * n_seqs)

    if seq > max_val:
        return None
    elif seq < min_val:
        if num_len(seq) != num_len(min_val):
            if num_len(min_val) % part_len == 0:
                return create_invalid_seq(min_val, min_val, max_val, part_len)
            else:
                return None

        while seq < min_val:
            new_part = str(int(seq_part) + 1)
            next_num = int(new_part * n_seqs)
            if not (seq := create_invalid_seq(next_num, min_val, max_val, part_len)):
                break

    return seq


def sequences_for_part_len(
    start: int, end: int, puzzle_part: int = None, part_len: int = None
) -> set[int]:
    sequences = set()
    current_num = start

    while current_num in range(start, end + 1):
        if puzzle_part == 1:
            if len_not_divisible_by_n(current_num, 2):
                current_num = get_next_higher_digit(current_num)
                continue
            part_len = num_len(current_num) // 2

        inv_seq = create_invalid_seq(
            current_num, min_val=current_num, max_val=end, part_len=part_len
        )

        if inv_seq is None:
            break
        elif inv_seq == current_num:
            sequences.add(inv_seq)
            if inv_seq == end:
                break
            current_num = create_invalid_seq(
                current_num, min_val=current_num + 1, max_val=end, part_len=part_len
            )
        else:
            current_num = inv_seq

    return sequences


@print_part
def solve(filepath: str, part: int = 1):
    ranges = parse_lines(filepath).pop().split(",")
    ranges = [tuple(map(int, r.split("-"))) for r in ranges]
    sum_sequences = 0
    for start, end in ranges:
        len_start, len_end = num_len(start), num_len(end)
        range_max_lens = tuple(range(len_start, len_end + 1))

        max_part_len = len_end // 2
        part_lens = (
            r
            for r in range(1, max_part_len + 1)
            if any(x % r == 0 for x in range_max_lens)
        )

        sequences = set()
        for part_len in part_lens:
            sequences |= sequences_for_part_len(
                start=start, end=end, puzzle_part=part, part_len=part_len
            )
        sum_sequences += sum(sequences)

    if "short" in filepath:
        print_ans(sum_sequences, correct_ans=1227775554 if part == 1 else 4174379265)
    else:
        print_ans(sum_sequences, correct_ans=44854383294 if part == 1 else 55647141923)


if __name__ == "__main__":
    # FILEPATH = "input_short.txt"
    FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
