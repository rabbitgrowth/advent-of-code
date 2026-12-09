# | seed      | extension blocks               | ...
# | a b c d e | a | c b | e d  c |  c  a  e  d | string
# | 0 1 2 3 4 | 5 | 6 7 | 8 9 10 | 11 12 13 14 | i: index into full string
#             | 0 | 1 2 | 3 4  5 |  6  7  8  9 | d: offset into extension part
#             | 0 | 1   | 3      |  6          | triangular number n(n+1)/2: starting offset of block
#             | 0 | 1   | 2      |  3          | n: block number
#             | 0 | 2   | 4      |  6          | 2n: starting index to copy from
#             | 0 | 0 1 | 0 1  2 |  0  1  2  3 | j: offset into block
#             | 0 | 2 1 | 4 3  2 |  6  5  4  3 | 2n-j: lower index to recurse into
#
# Find the largest n such that n(n+1)/2 <= d
#                          n^2 + n - 2d <= 0
# The roots are (-1 ± sqrt(1^2 - 4*1*(-2d))) / 2*1
#             = (-1 ± sqrt(1 + 8d)) / 2
# The parabola opens upward, so n lies between the two roots,
# and the largest integer n is floor((-1 + sqrt(1 + 8d)) / 2)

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
