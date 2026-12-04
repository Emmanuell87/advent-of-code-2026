import sys

forest = sys.stdin.read().splitlines()
R, C = len(forest), len(forest[0])

def in_bounds(r, c):
    return 0 <= r < R and 0 <= c < C

def is_tree(r, c):
    return in_bounds(r, c) and forest[r][c] == '#'

part1 = 0
part2 = 0

for r in range(R):
    for c in range(C):
        if not is_tree(r, c):
            continue

        # Part 1
        for c2 in range(c + 1, C):
            if is_tree(r, c2):
                d = c2 - c
                if is_tree(r + d, c) and is_tree(r + d, c2):
                    part1 += 1

        # Part 2
        for r2 in range(r + 1, R):
            for c2 in range(c + 1, C):
                if is_tree(r2, c2):
                    dr, dc = r2 - r, c2 - c
                    r3, c3 = r2 + dc, c2 - dr
                    r4, c4 = r  + dc, c  - dr
                    if is_tree(r3, c3) and is_tree(r4, c4):
                        part2 += 1

print("Part 1:", part1)
print("Part 2:", part1 + part2)
