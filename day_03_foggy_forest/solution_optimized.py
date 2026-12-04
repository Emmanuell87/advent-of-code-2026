import sys
from collections import defaultdict

forest = sys.stdin.read().splitlines()
R, C = len(forest), len(forest[0])

trees = [(r, c) for r in range(R) for c in range(C) if forest[r][c] == '#']
tree_set = set(trees)

by_row = defaultdict(list)
for r, c in trees:
    by_row[r].append(c)

# Part 1
part1 = 0
for r, cols in by_row.items():
    for i, c1 in enumerate(cols):
        for c2 in cols[i + 1:]:
            d = c2 - c1
            if (r + d, c1) in tree_set and (r + d, c2) in tree_set:
                part1 += 1

# Part 2
part2 = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        if r2 <= r1 or c2 <= c1:
            continue
        dr, dc = r2 - r1, c2 - c1
        r3, c3 = r2 + dc, c2 - dr
        r4, c4 = r1 + dc, c1 - dr
        if (r3, c3) in tree_set and (r4, c4) in tree_set:
            part2 += 1

print("Part 1:", part1)
print("Part 2:", part1 + part2)
