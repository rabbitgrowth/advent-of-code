from functools import reduce
from itertools import product

def to_func(op):
    if op.startswith('*'):
        return lambda x: str(int(x) * int(op.removeprefix('*')))
    elif op.startswith('/'):
        return lambda x: str(int(x) // int(op.removeprefix('/')))
    elif '->' in op:
        return lambda x: x.replace(*op.split('->'))
    elif op == 'bksp':
        return lambda x: x[:-1] or '0'
    elif op == 'oct':
        return lambda x: oct(int(x)).removeprefix('0o')
    else:
        return lambda x: x + op

with open('05.txt') as f:
    funcs = [
        to_func(op.removeprefix('[').removesuffix(']'))
        for op in f.read().split()
    ]

def compose(funcs):
    return reduce(lambda f, g: lambda x: f(g(x)), funcs, lambda x: x)

numbers = {
    int(compose(p)('0'))
    for n in range(4)
    for p in product(funcs, repeat=n)
}

print(sum(numbers))
