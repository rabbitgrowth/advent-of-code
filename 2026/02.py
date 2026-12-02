from itertools import chain, pairwise, starmap

COLOURS = 'roygbv'

with open('02.txt') as f:
    program = list(map(COLOURS.index, f.read().strip()))

def distance(a, b):
    return (b - a - 1) % 6 + 1

print(sum(starmap(distance, pairwise(chain([0], program)))))
