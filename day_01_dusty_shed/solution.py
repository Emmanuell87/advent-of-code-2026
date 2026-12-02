import sys
from collections import Counter
from math import prod

conteo = Counter(map(int, sys.stdin.buffer.read().split()))
ordenados = conteo.most_common()

parte_1 = prod(id_ for id_, _ in ordenados[:3])
parte_2 = prod(id_ for id_, _ in ordenados[-3:])

print("Parte 1:", parte_1)
print("Parte 2:", parte_2)