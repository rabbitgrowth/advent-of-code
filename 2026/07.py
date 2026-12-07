with open('07.txt') as f:
    instructions = dict(line.strip().split(' is ') for line in f)

def parse(point):
    return tuple(map(float, point.split(',')))

def location(obj):
    match instructions[obj].split():
        case 'at', point:
            return parse(point)
        case 'between', a, 'and', b:
            ax, ay = location(a)
            bx, by = location(b)
            x = (ax + bx) / 2
            y = (ay + by) / 2
            return x, y
        case d, 'from', a:
            x, y = location(a)
            dx, dy = parse(d)
            return x + dx, y + dy

print(','.join(map(str, map(int, location('SHOVEL')))))
