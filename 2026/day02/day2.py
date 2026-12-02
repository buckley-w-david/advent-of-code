from itertools import pairwise
from aocd import get_data

data = get_data(year=2026, day=2, block=True)

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def part_one(data):
    dst = 0
    for a, b in pairwise("r" + data):
        s = WAYPOINTS[a]
        e = WAYPOINTS[b]
        d = e - s
        if s >= e:
            d += 6
        dst += d
    return dst


ORDER = {"r": 0, "o": 5, "y": 4, "g": 3, "b": 2, "v": 1}


def part_two(data):
    data = sorted(data, key=lambda i: ORDER[i])
    return part_one("".join(data))


print(part_one(data))
print(part_two(data))
