import sys

PIPES = "|-F7LJ"
DIRECTIONS = ((-1, 0), (0, 1), (1, 0), (0, -1))
OPENINGS = {"|": (0, 2), "-": (1, 3), "F": (1, 2), "7": (2, 3), "L": (0, 1), "J": (0, 3), "#": ()}
WEIGHTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0}


class RollbackDSU:
    def __init__(self, size):
        self.parent = list(range(size))
        self.size = [1] * size
        self.history = []

    def find(self, node):
        while self.parent[node] != node:
            node = self.parent[node]
        return node

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.history.append(b)
        return True

    def rollback(self, mark):
        while len(self.history) > mark:
            child = self.history.pop()
            self.size[self.parent[child]] -= self.size[child]
            self.parent[child] = child


class Board:
    def __init__(self, grid):
        self.grid = grid
        self.rows, self.cols = len(grid), len(grid[0])
        self.empty = sum(row.count(".") for row in grid)
        self.placed = []
        self.dsu = RollbackDSU(self.rows * self.cols)

    def neighbor(self, r, c, direction):
        dr, dc = DIRECTIONS[direction]
        r, c = r + dr, c + dc
        inside = 0 <= r < self.rows and 0 <= c < self.cols
        return r, c, self.grid[r][c] if inside else "#"

    def options(self, r, c):
        valid = set(PIPES)
        for direction in range(4):
            tile = self.neighbor(r, c, direction)[2]
            if tile != ".":
                connected = (direction + 2) % 4 in OPENINGS[tile]
                valid = {pipe for pipe in valid if (direction in OPENINGS[pipe]) == connected}
        return valid

    def join(self, r, c, nr, nc):
        return self.dsu.union(r * self.cols + c, nr * self.cols + nc)

    def fill_forced(self):
        changed = True
        while changed:
            changed = False
            for r in range(self.rows):
                for c in range(self.cols):
                    if self.grid[r][c] == "." and len(valid := self.options(r, c)) == 1:
                        self.grid[r][c] = valid.pop()
                        self.empty -= 1
                        changed = True

    def join_filled(self):
        for r in range(self.rows):
            for c in range(self.cols):
                for direction in OPENINGS.get(self.grid[r][c], ()):
                    nr, nc, tile = self.neighbor(r, c, direction)
                    if direction in (1, 2) and tile != ".":
                        self.join(r, c, nr, nc)

    def place(self, r, c, pipe):
        self.grid[r][c] = pipe
        self.placed.append((r, c))
        self.empty -= 1
        for direction in OPENINGS[pipe]:
            nr, nc, tile = self.neighbor(r, c, direction)
            if tile != "." and not self.join(r, c, nr, nc) and self.empty:
                return False
        return True

    def propagate(self, r, c):
        pending = [(r, c)]
        while pending:
            r, c = pending.pop()
            for direction in range(4):
                nr, nc, tile = self.neighbor(r, c, direction)
                if tile != ".":
                    continue
                valid = self.options(nr, nc)
                if not valid:
                    return False
                if len(valid) == 1:
                    if not self.place(nr, nc, valid.pop()):
                        return False
                    pending.append((nr, nc))
        return True

    def undo(self, placed_mark, union_mark):
        while len(self.placed) > placed_mark:
            r, c = self.placed.pop()
            self.grid[r][c] = "."
            self.empty += 1
        self.dsu.rollback(union_mark)

    def search(self, start=0):
        for index in range(start, self.rows * self.cols):
            r, c = divmod(index, self.cols)
            if self.grid[r][c] == ".":
                break
        else:
            return True

        for pipe in sorted(self.options(r, c)):
            marks = len(self.placed), len(self.dsu.history)
            if self.place(r, c, pipe) and self.propagate(r, c) and self.search(index + 1):
                return True
            self.undo(*marks)
        return False

    def cost(self):
        return sum(
            WEIGHTS[tile] * (1 + r + 1000 * c)
            for r, row in enumerate(self.grid)
            for c, tile in enumerate(row)
            if tile != "."
        )


sys.setrecursionlimit(10_000)
board = Board([list(line) for line in sys.stdin.read().split()])

board.fill_forced()
print("Part 1:", board.cost())

board.join_filled()
board.search()
print("Part 2:", board.cost())
