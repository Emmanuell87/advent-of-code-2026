import heapq
import sys
from collections import deque

MOVES = ((1, 0), (-1, 0), (0, 1), (0, -1))


def shelter_distances(grid):
    rows, cols = len(grid), len(grid[0])
    distances = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                distances[r][c] = 0
                queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and distances[nr][nc] == -1:
                distances[nr][nc] = distances[r][c] + 1
                queue.append((nr, nc))
    return distances


def fewest_commands(grid, distances, robots):
    rows, cols = len(grid), len(grid[0])

    def move(position, dr, dc):
        r, c = position[0] + dr, position[1] + dc
        return (r, c) if 0 <= r < rows and 0 <= c < cols and grid[r][c] != "#" else position

    def estimate(positions):
        return max(distances[r][c] for r, c in positions)

    start = tuple(robots)
    queue = [(estimate(start), 0, start)]
    seen = {start}
    while queue:
        _, cost, positions = heapq.heappop(queue)
        for dr, dc in MOVES:
            moved = tuple(move(position, dr, dc) for position in positions)
            if moved in seen:
                continue
            if all(grid[r][c] == "S" for r, c in moved):
                return cost + 1
            seen.add(moved)
            heapq.heappush(queue, (cost + 1 + estimate(moved), cost + 1, moved))
    return 0


regions = [block.splitlines() for block in sys.stdin.read().strip().split("\n\n")]

part1 = part2 = 1
for lines in regions:
    grid = [list(line) for line in lines]
    robots = [(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "@"]
    distances = shelter_distances(grid)
    part1 *= sum(distances[r][c] for r, c in robots)
    part2 *= fewest_commands(grid, distances, robots)

print("Part 1:", part1)
print("Part 2:", part2)
