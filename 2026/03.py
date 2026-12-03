#   v
# a<--b
#     |
#     |vi
#     v
# d<--c

with open('03.txt') as f:
    p = set()

    for x, line in enumerate(f):
        for y, char in enumerate(line.strip()):
            if char == '#':
                p.add(complex(x, y))

part1 = 0
part2 = 0

for a in p:
    for b in p:
        if a != b:
            v = a - b
            c = b + v * 1j
            d = c + v
            square  = c in p and d in p
            rotated = v.real and v.imag
            part1 += square and not rotated
            part2 += square

print(part1 // 4)
print(part2 // 4)
