from __future__ import annotations

import itertools
import sys
from collections import defaultdict
from queue import PriorityQueue, Queue
from typing import TYPE_CHECKING, Callable, Iterable

if TYPE_CHECKING:
    from tools.generic_types import BaseState

    NumericType = int | float
    Path = list[type(BaseState)]


"""
https://www.redblobgames.com/pathfinding/a-star/introduction.html
"""


def get_path(xn: BaseState, prev_rc: dict[BaseState, BaseState]) -> Path:
    path = [xn]
    while rc := prev_rc[path[-1]]:
        path.append(rc)
    path.reverse()
    return path


def bfs(start_rc: BaseState, end_rc: BaseState, next_states: Callable) -> Path:
    """
    Breadth First Search.
    """
    prev_rc = {start_rc: None}  # keys: already seen RCs
    to_explore = Queue()
    to_explore.put(start_rc)

    while not to_explore.empty():
        rc = to_explore.get()

        if rc == end_rc:
            return get_path(end_rc, prev_rc)

        neighbours = set(next_states(rc)) - set(prev_rc.keys())
        for nrc in neighbours:
            to_explore.put(nrc)
            prev_rc[nrc] = rc
    else:
        raise RuntimeError("No shortest path found.")


def dijkstra(
    x0: Iterable[BaseState],
    next_states: Callable[[BaseState], Iterable[BaseState]],
    transition_cost: Callable[[BaseState, BaseState], NumericType],
    break_condition: Callable[[BaseState], bool],
    heuristic: Callable[[BaseState], NumericType] = lambda x: 0,
):
    prev_rc = {}
    running_costs = defaultdict(lambda: sys.maxsize)
    to_explore = PriorityQueue()
    counter = itertools.count()

    for x in x0:
        prev_rc[x] = None
        running_costs[x] = 0
        to_explore.put((0, next(counter), x))

    while not to_explore.empty():
        _, _, x = to_explore.get()

        if break_condition(x):
            return running_costs[x], get_path(x, prev_rc)

        next_xs = next_states(x)
        for x_next in next_xs:
            cost = running_costs[x] + transition_cost(x, x_next)
            if cost < running_costs[x_next]:
                running_costs[x_next] = cost
                priority = cost + heuristic(x_next)
                to_explore.put((priority, next(counter), x_next))
                prev_rc[x_next] = x


def multipath_dijkstra(
    x0: Iterable[BaseState],
    next_states: Callable[[BaseState], Iterable[BaseState]],
    transition_cost: Callable[[BaseState, BaseState], NumericType],
    break_condition: Callable[[BaseState], bool],
    heuristic: Callable[[BaseState], NumericType] = lambda x: 0,
) -> tuple[dict[BaseState, NumericType], dict[BaseState, set[BaseState]]]:
    prev_rc = defaultdict(set)
    running_costs = defaultdict(lambda: sys.maxsize)
    to_explore = PriorityQueue()
    counter = itertools.count()

    for x in x0:
        prev_rc[x] = None
        running_costs[x] = 0
        to_explore.put((0, next(counter), x))

    while not to_explore.empty():
        _, _, x = to_explore.get()

        if break_condition(x):
            break

        next_xs = next_states(x)
        for x_next in next_xs:
            cost = running_costs[x] + transition_cost(x, x_next)
            if cost < running_costs[x_next]:
                running_costs[x_next] = cost
                priority = cost + heuristic(x_next)
                to_explore.put((priority, next(counter), x_next))
                prev_rc[x_next].add(x)
            elif cost == running_costs[x_next]:
                priority = cost + heuristic(x_next)
                to_explore.put((priority, next(counter), x_next))
                prev_rc[x_next].add(x)

    return running_costs, prev_rc
