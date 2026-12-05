def read_input(inpf):
    with open(inpf) as f:
        return [b.strip() for b in f.read().split() if b.strip()]

def run(op, value):
    if 'bksp' in op:
        if value >= 0 and value <= 9:
            return 0
        else:
            return value // 10
    elif 'oct' in op:
        return int(oct(value)[2:])
    elif '->' in op:
        return int(str(value).replace(op[1], op[4]))
    elif '/' in op:
        return value // int(op[2])
    elif '*' in op:
        return value * int(op[2])
    else:
        if len(op) != 3:
            raise Exception('Unknown op:' + op)
        v = int(op[1])
        return value * 10 + v


def part1(ops):
    q = []
    for o in ops:
        q.append((o, 0, []))
    
    seen = {}

    while q:
        op, value, presses = q[0]
        q = q[1:]
        nv = run(op, value)
        
        if seen.get(nv) is None:
            seen[nv] = []
        seen[nv].append(presses + [op])

        if len(presses) == 2:
            continue
        for oo in ops:
            q.append((oo, nv, presses + [op]))

    return sum(seen.keys())


def part2(ops):
    g = {}
    for i in range(10000):
        g[i] = []
        for o in ops:
            v = run(o, i)
            if v < 10000:
                g[i].append(v)
    
    q = [0]
    seen = set()
    while q:
        v = q[0]
        q = q[1:]
        if v in seen:
            continue
        seen.add(v)
        for vv in g[v]:
            q.append(vv)
    return sum(seen)


print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))