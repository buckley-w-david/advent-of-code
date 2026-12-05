from aocd import get_data

data = get_data(year=2026, day=4, block=True)


def parse(data):
    return [list(l) for l in data.splitlines()]


def compare(pattern, segment):
    for i, (a, b) in enumerate(zip(pattern, segment)):
        if a != b:
            if a == "?":
                pattern[i] = b
            elif b != "?":
                return False
    return True


def part_one(data):
    data = parse(data)
    t = 0
    for line in data:
        for length in range(1, len(line)):
            pattern = line[:length]
            for i in range(length, len(line), length):
                if not compare(pattern, line[i : i + length]):
                    break
            else:
                t += length
                break
        else:
            t += len(line)
    return t


def part_two(data):
    return part_one(data.replace("\n", ""))


print(part_one(data))
print(part_two(data))
