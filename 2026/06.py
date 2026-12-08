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

coord_to_node = {}
node_to_coord = {}

for i, diagonal in enumerate(diagonals):
    for j, node in enumerate(diagonal):
        if node is not None:
            coord = i - j, j
            coord_to_node[coord] = node
            node_to_coord[node] = coord

width  = len(diagonals) // 2 + 1
middle = width // 2
print(coord_to_node[middle, middle])

ax, ay = node_to_coord[1]
bx, by = node_to_coord[2]
cx, cy = node_to_coord[3]
dx, dy = node_to_coord[2026]

ux, uy = bx - ax, by - ay
vx, vy = cx - ax, cy - ay
wx, wy = dx - ax, dy - ay

# a*u + b*v = w
# a*(ux,uy) + b*(vx,vy) = (wx,wy)
# a*ux + b*vx = wx ... (1)
# a*uy + b*vy = wy ... (2)
# (1)*vy:  a*ux*vy + b*vx*vy = vy*wx ... (3)
# (2)*vx:  a*uy*vx + b*vx*vy = vx*wy ... (4)
# (4)-(3): a*(uy*vx - ux*vy) = vx*wy - vy*wx
# (1)*uy:  a*ux*uy + b*uy*vx = uy*wx ... (5)
# (2)*ux:  a*ux*uy + b*ux*vy = ux*wy ... (6)
# (5)-(6): b*(uy*vx - ux*vy) = uy*wx - ux*wy
a = (vx*wy - vy*wx) / (uy*vx - ux*vy)
b = (uy*wx - ux*wy) / (uy*vx - ux*vy)

new_ax, new_ay = 47, 30
new_bx, new_by = 29, 59
new_cx, new_cy = 56, 35

new_ux, new_uy = new_bx - new_ax, new_by - new_ay
new_vx, new_vy = new_cx - new_ax, new_cy - new_ay

new_wx = a * new_ux + b * new_vx
new_wy = a * new_uy + b * new_vy

new_dx, new_dy = new_ax + new_wx, new_ay + new_wy
print(f'{new_dx},{new_dy}')
