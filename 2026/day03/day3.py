from itertools import permutations
from aoc_utils import Grid
from aocd import get_data

data = get_data(year=2026, day=3, block=True)


def parse(data):
    return Grid.parse(data)


def part_one(data):
    grid = parse(data)
    assert grid.width == grid.height

    squares = 0
    for top_left, sym in grid.row_major_with_index():
        y, x = top_left
        if sym == ".":
            continue
        length = grid.width - max(y, x)
        for i in range(1, length):
            top_right = (y, x + i)
            bottom_left = (y + i, x)
            bottom_right = (y + i, x + i)
            if (
                grid[top_right] == "#"
                and grid[bottom_left] == "#"
                and grid[bottom_right] == "#"
            ):
                squares += 1
    return squares


def part_two(data):
    grid = parse(data)
    assert grid.width == grid.height

    squares = set()
    trees = set()
    for yx, sym in grid.row_major_with_index():
        if sym == ".":
            continue
        trees.add(yx)

    for a, b in permutations(trees, 2):
        (y1, x1), (y2, x2) = a, b
        if y1 > y2 or x1 > x2:
            continue
        dy = y2 - y1
        dx = x2 - x1

        top_left = a
        top_right = b
        bottom_left = (y1 + dx, x1 - dy)
        bottom_right = (y2 + dx, x2 - dy)
        if bottom_left in trees and bottom_right in trees:
            squares.add(tuple(sorted([top_left, top_right, bottom_left, bottom_right])))
    return len(squares)


print(part_one(data))
print(part_two(data))
