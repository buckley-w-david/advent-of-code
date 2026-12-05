from aocd import get_data

data = get_data(year=2026, day=4, block=True)


def parse(data):
    return [l for l in data.splitlines()]


def compare(pattern, segment):
    new_pattern = []
    for a, b in zip(pattern, segment):
        if a != b:
            if a == "?":
                new_pattern.append(b)
            elif b != "?":
                return False
            else:
                new_pattern.append(a)
        else:
            new_pattern.append(a)
    return "".join(new_pattern)


def part_one(data):
    data = parse(data)
    t = 0
    for line in data:
        for length in range(1, len(line)):
            substr = line[:length]
            for i in range(length, len(line), length):
                substr = compare(substr, line[i : i + length])
                if not substr:
                    break
            else:
                t += length
                break
        else:
            t += len(line)
    return t


def part_two(data):
    data = parse(data)
    return part_one("".join(data))


print(part_one(data))
print(part_two(data))
