import sys
from math import isqrt

EXTRA_START = 10 ** 14


def source_position(position, seed_length):
    t = position - seed_length
    n = (isqrt(1 + 8 * t) - 1) // 2
    if n * (n + 1) // 2 < t:
        n += 1
    letters_after = n * (n + 1) // 2 - t
    return n + letters_after


def get_password(seed, start, length):
    password = [None] * length
    for i in range(length):
        position = start + i
        while position > len(seed):
            position = source_position(position, len(seed))
        password[i] = seed[position - 1]
    return "".join(password)


seed, start, length = [line.split()[-1] for line in sys.stdin.read().splitlines() if line]
start, length = int(start), int(length)

print("Part 1:", get_password(seed, start, length))
print("Part 2:", get_password(seed, start + EXTRA_START, length))
