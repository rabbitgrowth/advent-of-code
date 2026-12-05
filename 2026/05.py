from itertools import count

def to_f(op):
    if op.startswith('*'):
        f = lambda x: x * int(op[1:])
    elif op.startswith('/'):
        f = lambda x: x // int(op[1:])
    elif '->' in op:
        f = lambda x: int(str(x).replace(*op.split('->')))
    elif op == 'bksp':
        f = lambda x: x // 10
    elif op == 'oct':
        f = lambda x: int(oct(x).removeprefix('0o'))
    else:
        f = lambda x: x * 10 + int(op)

    return restrict(f)

def restrict(f):
    return lambda x: x if (y := f(x)) > 9999 else y

with open('05.txt') as f:
    fs = [
        to_f(op.removeprefix('[').removesuffix(']'))
        for op in f.read().split()
    ]

xs = ys = {0}

for i in count():
    if i == 3:
        print(sum(xs))
    ys = {f(x) for f in fs for x in ys} - xs
    if not ys:
        break
    xs |= ys

print(sum(xs))
