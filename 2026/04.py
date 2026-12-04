from itertools import batched, combinations, count, starmap

with open('04.txt') as f:
    strings = f.read().splitlines()

def equal(A, B):
    return all('?' in (a, b) or a == b for a, b in zip(A, B))

def cycle_length(string):
    for length in count(1):
        if all(starmap(equal, combinations(batched(string, length), 2))):
            return length

print(sum(map(cycle_length, strings)))
print(cycle_length(''.join(strings)))
