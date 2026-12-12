import sys

TARGET = 2026
INF = 10**18


def parse(line):
    body, _, condition = line.partition(" if ")
    tokens = body.split()
    if tokens[2] == "acc":
        sign, offset = 1, int(tokens[4])
    else:
        sign, offset = -1, int(tokens[2])
    low, high = -INF, INF
    if condition:
        _, operator, bound = condition.split()
        if operator == "<":
            high = int(bound) - 1
        else:
            low = int(bound) + 1
    return sign, offset, low, high


def sum_overlaps(pieces):
    changes = {}
    for low, high, weight in pieces:
        changes[low] = changes.get(low, 0) + weight
        changes[high + 1] = changes.get(high + 1, 0) - weight
    points = sorted(changes)
    result, weight = [], 0
    for point, next_point in zip(points, points[1:]):
        weight += changes[point]
        if weight == 0:
            continue
        if result and result[-1][2] == weight and result[-1][1] + 1 == point:
            result[-1] = (result[-1][0], next_point - 1, weight)
        else:
            result.append((point, next_point - 1, weight))
    return result


program = [parse(line) for line in sys.stdin.read().splitlines()]

acc = TARGET
for sign, offset, low, high in program:
    if low <= acc <= high:
        acc = sign * acc + offset
print("Part 1:", acc)

histogram = [(-INF, INF, 1)]
for sign, offset, cond_low, cond_high in program:
    pieces = []
    for low, high, weight in histogram:
        for a, b in ((low, min(high, cond_low - 1)), (max(low, cond_high + 1), high)):
            if a <= b:
                pieces.append((a, b, weight))
        a, b = max(low, cond_low), min(high, cond_high)
        if a <= b:
            pieces.append((a + offset, b + offset, weight) if sign == 1 else (offset - b, offset - a, weight))
    histogram = sum_overlaps(pieces)

print("Part 2:", next((weight for low, high, weight in histogram if low <= TARGET <= high), 0))
