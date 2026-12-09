with open('08.txt') as f:
    values = (line.split()[-1] for line in f)
    seed   = next(values)
    start  = int(next(values)) - 1
    length = int(next(values))

def char(i):
    if 0 <= i < len(seed):
        return seed[i]
    d = i - len(seed)
    n = int(((1 + 8 * d) ** 0.5 - 1) / 2)
    j = d - n * (n + 1) // 2
    return char(2 * n - j)

offset = 100000000000000

print(''.join(map(char, range(start,          start          + length))))
print(''.join(map(char, range(start + offset, start + offset + length))))
