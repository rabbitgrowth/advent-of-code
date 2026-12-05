from itertools import count, product, starmap

with open('05.txt') as f:
    fs = [word[1:-1] for word in f.read().split()]

def call(f, x):
    match tuple(f):
        case y,:
            z = x * 10 + int(y)
        case '*', y:
            z = x * int(y)
        case '/', y:
            z = x // int(y)
        case a, '-', '>', b:
            z = int(str(x).replace(a, b))
        case 'o', 'c', 't':
            z = int(oct(x)[2:])
        case 'b', 'k', 's', 'p':
            z = x // 10

    return x if z > 9999 else z

xs = ys = {0}

for i in count():
    if i == 3:
        print(sum(xs))
    ys = set(starmap(call, product(fs, ys))) - xs
    if not ys:
        break
    xs |= ys

print(sum(xs))
