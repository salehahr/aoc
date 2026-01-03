from functools import cache

from tools import parse_lines, print_ans, print_part
from tools.generic_types import Coordinates

LineSegment = tuple[Coordinates, Coordinates]


@cache
def area(c1: Coordinates, c2: Coordinates) -> int:
    return (abs(c1.r - c2.r) + 1) * (abs(c1.c - c2.c) + 1)


@cache
def calc_ab(c1: Coordinates, c2: Coordinates) -> tuple[int, int]:
    a = c2.c - c1.c
    b = c1.r - c2.r
    return a, b


@cache
def has_intersection(vert_ray: LineSegment, horz_ray: LineSegment) -> bool:
    # (y1, x1), (y2, x2) = vert_ray
    col = vert_ray[0].c
    # (y3, x3), (y4, x4) = horz_ray
    horz_cols = sorted(x.c for x in horz_ray)
    return col in range(horz_cols[0], horz_cols[1] + 1)
    # a1, b1 = calc_ab(*ls1)
    # a2, b2 = calc_ab(*ls2)
    # determinant = a1*b2 - a2*b1
    # determinant = (x1 - x2)*(y3 - y4) - (y1 - y2)*(x3 - x4)
    # print(vert_ray, horz_ray, determinant)
    # return determinant != 0


@print_part
def solve(filepath: str, part: int = 1):
    coords = [Coordinates(*map(int, line.split(","))) for line in parse_lines(filepath)]
    line_segments = [(coords[c], coords[c + 1]) for c in range(-1, len(coords) - 1)]
    horz_line_segments = [ls for ls in line_segments if ls[0].r == ls[1].r]
    vert_line_segments = [ls for ls in line_segments if ls[0].c == ls[1].c]

    @cache
    def is_in_polygon(point: Coordinates) -> bool:
        if point in coords:
            return True

        vert_ray = (Coordinates(0, point.c), point)
        vert_ls_before = [
            ls for ls in vert_line_segments if ls[0].r <= point.r and ls[0].c == point.c
        ]
        if vert_ls_before:
            return True

        horz_ls_before = [ls for ls in horz_line_segments if ls[0].r < point.r]
        ray_intersections = sum(has_intersection(vert_ray, ls) for ls in horz_ls_before)

        return ray_intersections % 2 != 0

    area_dict = {}
    for i, c1 in enumerate(coords):
        for c2 in coords[i + 1 :]:
            s1 = Coordinates(c1.r, c2.c)
            s2 = Coordinates(c2.r, c1.c)
            if {s1, s2} & {c1, c2}:
                continue
            print(c1, c2, s1, s2)
            s1_in_polygon = is_in_polygon(s1)
            s2_in_polygon = is_in_polygon(s2)
            area_is_in_polygon = s1_in_polygon and s2_in_polygon
            if part == 1 or area_is_in_polygon:
                area_dict[(c1, c2)] = area(c1, c2)
                # print(c1, c2, s1, s2, area_dict[(c1, c2)], s1_in_polygon, s2_in_polygon)
    area_dict = {k: v for k, v in sorted(area_dict.items(), key=lambda x: x[1])}
    max_area = max(area_dict.values())

    if "short" in filepath:
        print_ans(max_area, correct_ans=50 if part == 1 else 24)
    else:
        print_ans(
            max_area, correct_ans=4750297200 if part == 1 else 4743635456
        )  # too high


if __name__ == "__main__":
    FILEPATH = "input_short.txt"
    # FILEPATH = "input.txt"

    solve(FILEPATH, part=1)
    solve(FILEPATH, part=2)
