from itertools import count, product, starmap

with open('05.txt') as f:
    fs = [word[1:-1] for word in f.read().split()]

def call(f, x):
    if f.startswith('*'):
        y = x * int(f[1:])
    elif f.startswith('/'):
        y = x // int(f[1:])
    elif '->' in f:
        y = int(str(x).replace(*f.split('->')))
    elif f == 'bksp':
        y = x // 10
    elif f == 'oct':
        y = int(oct(x)[2:])
    else:
        y = x * 10 + int(f)

    return x if y > 9999 else y

xs = ys = {0}

for i in count():
    if i == 3:
        print(sum(xs))
    ys = set(starmap(call, product(fs, ys))) - xs
    if not ys:
        break
    xs |= ys

print(sum(xs))
