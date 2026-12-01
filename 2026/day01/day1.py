from collections import Counter
from aoc_utils import *
from aocd import get_data

data = get_data(year=2026, day=1, block=True)


def parse(data):
    return ints(data)


def common_product(counter, n):
    product = 1
    for n, _ in counter.most_common(n):
        product *= n

    return product


def part_one(data):
    return common_product(Counter(parse(data)), 3)


def part_two(data):
    common = Counter(parse(data))
    for i in common:
        common[i] = -common[i]

    return common_product(common, 3)


print(part_one(data))
print(part_two(data))
