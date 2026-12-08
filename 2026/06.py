import re
from collections import defaultdict
from itertools   import pairwise

nodes = set()

with open('06.txt') as f:
    graph = defaultdict(set)
    for line in f:
        node, *neighbours = map(int, re.findall(r'\d+', line))
        nodes.add(node)
        for neighbour in neighbours:
            graph[node].add(neighbour)
            graph[neighbour].add(node)
            nodes.add(neighbour)

for node, neighbours in graph.items():
    if len(neighbours) == 2:
        break

seen      = {node, *neighbours}
diagonals = [[node], list(neighbours)]

while nodes - seen:
    # A-C-F
    # | |
    # B-E
    # |
    # D
    As, BCs = diagonals[-2:]
    Es = []
    for A, (B, C) in zip(As, pairwise(BCs), strict=True):
        if B is None or C is None:
            E = None
        else:
            [E] = graph[B] & graph[C] - {A}
        Es.append(E)
        seen.add(E)
    [D] = graph[BCs[ 0]] - seen or [None]
    [F] = graph[BCs[-1]] - seen or [None]
    seen.update([D, F])
    diagonals.append([D, *Es, F])

coords = {}

for i, diagonal in enumerate(diagonals):
    for j, node in enumerate(diagonal):
        if node is not None:
            coords[i - j, j] = node

width  = len(diagonals) // 2 + 1 # assume square
middle = width // 2
print(coords[middle, middle])
