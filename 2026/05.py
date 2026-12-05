from itertools import count

def to_f(op):
    if op.startswith('*'):
        return lambda x: x * int(op[1:])
    elif op.startswith('/'):
        return lambda x: x // int(op[1:])
    elif '->' in op:
        return lambda x: int(str(x).replace(*op.split('->')))
    elif op == 'bksp':
        return lambda x: x // 10
    elif op == 'oct':
        return lambda x: int(oct(x).removeprefix('0o'))
    else:
        return lambda x: x * 10 + int(op)

def restrict(f):
    def g(x):
        y = f(x)
        return x if y > 9999 else y
    return g

with open('05.txt') as f:
    fs = [
        restrict(to_f(op.removeprefix('[').removesuffix(']')))
        for op in f.read().split()
    ]

xs = {0}

for i in count():
    if i == 3:
        print(sum(xs))
    new_xs = {f(x) for f in fs for x in xs}
    if new_xs <= xs:
        break
    xs |= new_xs

print(sum(xs))
