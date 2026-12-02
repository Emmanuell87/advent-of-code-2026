valores = {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6}
distances = [valores[w] for w in input().strip()]

def sum_distances(distances):
    ans = 0
    actual = 6

    for nxt in distances:
        ans += ((nxt - actual) % 6) or 6
        actual = nxt

    return ans

print("Parte 1:", sum_distances(distances))
print("Parte 2:", sum_distances(sorted(distances, reverse=True)))