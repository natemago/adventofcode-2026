def read_input(inpf):
    with open(inpf) as f:
        return f.read().strip()


wpidx = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}


def part1(program):
    wpidx = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
    }
    pos = 0
    for p in program:
        x = (wpidx[p] - pos % 6) % 6
        if x == 0:
            x = 6
        pos += x
    return pos


def part2(program):
    pp = {}
    for p in program:
        pp[p] = pp.get(p, 0) + 1

    pos = 0
    while len(pp):
        best_p = None
        best_pos = None
        for p in pp:
            x = (wpidx[p] - pos % 6) % 6
            if x == 0:
                x = 6
            if best_pos is None or (pos + x) > best_pos:
                best_pos = pos + x
                best_p = p
        pp[best_p] -= 1
        if pp[best_p] == 0:
            del pp[best_p]
        pos = best_pos
    return pos


print('Part 1:', part1(read_input('input')))
print('Part 2: ', part2(read_input('input')))