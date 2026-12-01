def read_input(filename):
    with open(filename) as f:
        return [int(n) for n in f.readlines()]


def part1(ids):
    idm = {}
    for i in ids:
        idm[i] = idm.get(i, 0) + 1
    items = list(sorted(idm.items(), key=lambda t: t[1], reverse=True))
    return items[0][0] * items[1][0] * items[2][0]


def part2(ids):
    idm = {}
    for i in ids:
        idm[i] = idm.get(i, 0) + 1
    items = list(sorted(idm.items(), key=lambda t: t[1]))
    return items[0][0] * items[1][0] * items[2][0]

print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))
