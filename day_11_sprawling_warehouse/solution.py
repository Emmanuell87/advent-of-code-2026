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


def merge(ranges):
    ranges.sort()
    merged = []
    for low, high in ranges:
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


program = [parse(line) for line in sys.stdin.read().splitlines()]

acc = TARGET
for sign, offset, low, high in program:
    if low <= acc <= high:
        acc = sign * acc + offset
print("Part 1:", acc)

ranges = [(TARGET, TARGET)]
for sign, offset, cond_low, cond_high in reversed(program):
    previous = []
    for low, high in ranges:
        for a, b in ((low, min(high, cond_low - 1)), (max(low, cond_high + 1), high)):
            if a <= b:
                previous.append((a, b))
        a, b = (low - offset, high - offset) if sign == 1 else (offset - high, offset - low)
        a, b = max(a, cond_low), min(b, cond_high)
        if a <= b:
            previous.append((a, b))
    ranges = merge(previous)

print("Part 2:", sum(high - low + 1 for low, high in ranges))
