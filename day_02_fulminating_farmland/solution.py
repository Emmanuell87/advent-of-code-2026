color_values = {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6}
distances = [color_values[w] for w in input().strip()]

def sum_distances(distances):
    ans = 0
    current = 6

    for nxt in distances:
        ans += ((nxt - current) % 6) or 6
        current = nxt

    return ans

print("Part 1:", sum_distances(distances))
print("Part 2:", sum_distances(sorted(distances, reverse=True)))
