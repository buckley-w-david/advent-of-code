from collections import deque
from functools import cache
import re
from aocd import get_data

data = get_data(year=2026, day=5, block=True)


APPEND = re.compile(r"\[(\d+)\]")
MULT = re.compile(r"\[\*(\d+)\]")
DIV = re.compile(r"\[/(\d+)\]")
REPLACE = re.compile(r"\[(\d+)->(\d+)\]")
OCTAL = re.compile(r"\[oct\]")
BACK = re.compile(r"\[bksp\]")


def parse(data):
    buttons = []
    for op in data.split(" "):
        if m := APPEND.match(op):
            d = int(m.group(1))
            buttons.append(lambda x, d=d: x * 10 + d)
        elif m := MULT.match(op):
            d = int(m.group(1))
            buttons.append(lambda x, d=d: x * d)
        elif m := DIV.match(op):
            d = int(m.group(1))
            buttons.append(lambda x, d=d: x // d)
        elif m := REPLACE.match(op):
            a, b = m.group(1), m.group(2)
            buttons.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))
        elif OCTAL.match(op):
            buttons.append(lambda x: int(oct(x)[2:]))
        elif BACK.match(op):
            buttons.append(lambda x: x // 10)

    return buttons


def part_one(data):
    buttons = parse(data)
    seen = set()
    queue = deque([(0, 0)])
    while queue:
        value, depth = queue.popleft()
        if value in seen or depth > 3:
            continue
        seen.add(value)
        for button in buttons:
            v = button(value)
            queue.append((v, depth + 1))

    return sum(seen)


def part_two(data):
    buttons = parse(data)
    seen = set()
    queue = deque([(0, 0)])
    while queue:
        value, depth = queue.popleft()
        if value in seen:
            continue
        seen.add(value)
        for button in buttons:
            v = button(value)
            if v >= 10_000:
                continue
            queue.append((v, depth + 1))

    return sum(seen)


print(part_one(data))
print(part_two(data))
