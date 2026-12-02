from collections import Counter
from itertools   import chain, pairwise, starmap

COLOURS = ' oygbvr'

with open('02.txt') as f:
    program = list(map(COLOURS.index, f.read().strip()))

def distance_between(a, b):
    return (b - a - 1) % 6 + 1

def distance(program):
    return sum(starmap(distance_between, pairwise(chain([0], program))))

print(distance(program))
print(distance(sorted(program, reverse=True)))
