import sys
from math import isqrt

EXTRA_START = 10 ** 14
PREFIX_SIZE = 10 ** 6


def build_prefix(seed, size):
    text = bytearray(seed, "ascii")
    n = 1
    while len(text) < size:
        text += text[n - 1:2 * n - 1][::-1]
        n += 1
    return bytes(text)


def extract(first, last, prefix, seed_length):
    if first <= len(prefix):
        known = prefix[first - 1:last]
        if last <= len(prefix):
            return known
        return known + extract(len(prefix) + 1, last, prefix, seed_length)

    pieces = []
    while first <= last:
        t = first - seed_length
        n = (isqrt(1 + 8 * t) - 1) // 2
        if n * (n + 1) // 2 < t:
            n += 1
        block_end = seed_length + n * (n + 1) // 2
        stop = min(last, block_end)
        source = extract(n + block_end - stop, n + block_end - first, prefix, seed_length)
        pieces.append(source[::-1])
        first = stop + 1
    return b"".join(pieces)


def get_password(prefix, seed_length, start, length):
    return extract(start, start + length - 1, prefix, seed_length).decode()


seed, start, length = [line.split()[-1] for line in sys.stdin.read().splitlines() if line]
start, length = int(start), int(length)
prefix = build_prefix(seed, PREFIX_SIZE)

print("Part 1:", get_password(prefix, len(seed), start, length))
print("Part 2:", get_password(prefix, len(seed), start + EXTRA_START, length))
