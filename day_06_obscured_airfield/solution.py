import sys
from collections import deque, defaultdict

SEARCH = 2026

ORIENTATIONS = [
    (1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
    (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0),
]


def read_graph(lines):
    graph = defaultdict(set)
    for line in lines:
        light, others = line.split("-")
        for other in others.split(","):
            graph[int(light)].add(int(other))
            graph[int(other)].add(int(light))
    return graph


def distances(graph, sources):
    dist = {source: 0 for source in sources}
    queue = deque(sources)
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in dist:
                dist[neighbor] = dist[light] + 1
                queue.append(neighbor)
    return dist


def layout(graph, corner):
    dist = distances(graph, [corner])
    first, second = graph[corner]
    coords = {corner: (0, 0), first: (1, 0), second: (0, 1)}

    def parents(light):
        return [p for p in graph[light] if dist[p] < dist[light]]

    for light in dist:
        if light in coords:
            continue
        found = parents(light)
        if len(found) == 2:
            (ax, ay), (bx, by) = coords[found[0]], coords[found[1]]
            coords[light] = (max(ax, bx), max(ay, by))
        else:
            parent = found[0]
            grandparent = parents(parent)[0]
            (px, py), (gx, gy) = coords[parent], coords[grandparent]
            coords[light] = (2 * px - gx, 2 * py - gy)
    return coords


def transform(matrix, offset, point):
    a, b, c, d = matrix
    x, y = point
    return a * x + b * y + offset[0], c * x + d * y + offset[1]


def locate(coords, references, search):
    anchor, anchor_real = next(iter(references.items()))
    for matrix in ORIENTATIONS:
        x, y = transform(matrix, (0, 0), coords[anchor])
        offset = (anchor_real[0] - x, anchor_real[1] - y)
        if all(transform(matrix, offset, coords[light]) == real for light, real in references.items()):
            return transform(matrix, offset, coords[search])
    raise ValueError("no orientation matches the references")


connections, coordinates = sys.stdin.read().split("---")
graph = read_graph(connections.split())
references = {
    light: tuple(map(int, pair.split(",")))
    for light, pair in enumerate(coordinates.split(), start=1)
}
corners = [light for light, wires in graph.items() if len(wires) == 2]

from_corners = distances(graph, corners)
print("Part 1:", max(from_corners, key=from_corners.get))

x, y = locate(layout(graph, corners[0]), references, SEARCH)
print("Part 2:", f"{x},{y}")
