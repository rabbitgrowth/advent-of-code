from collections import Counter
from itertools   import chain, pairwise, starmap

COLOURS = 'roygbv'

with open('02.txt') as f:
    program = list(map(COLOURS.index, f.read().strip()))

def distance_between(a, b):
    return (b - a - 1) % 6 + 1

print(sum(starmap(distance_between, pairwise(chain([0], program)))))

a              = 0
total_distance = 0
instructions   = Counter(program)

while instructions:
    max_distance     = 0
    best_instruction = None

    for b in instructions:
        distance = distance_between(a, b)
        if distance > max_distance:
            max_distance = distance
            best_instruction = b

    total_distance += max_distance
    instructions[best_instruction] -= 1
    instructions = +instructions
    a = best_instruction

print(total_distance)
