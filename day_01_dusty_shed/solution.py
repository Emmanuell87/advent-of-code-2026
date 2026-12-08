import sys
from collections import Counter
from math import prod

counts = Counter(map(int, sys.stdin.buffer.read().split()))
ranked = counts.most_common()

part1 = prod(id_ for id_, _ in ranked[:3])
part2 = prod(id_ for id_, _ in ranked[-3:])

print("Part 1:", part1)
print("Part 2:", part2)
