import math

def read_input(inpf):
    with open(inpf) as f:
        instructions = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            lid, lights = line.split('-')
            lid = int(lid)
            lights = [int(l.strip()) for l in lights.split(',') if l.strip()]
            instructions.append((lid, lights))
        return instructions


def to_graph(instructions):
    g = {}
    for lid, lights in instructions:
        if g.get(lid) is None:
            g[lid] = set()
        for l in lights:
            g[lid].add(l)
            if g.get(l) is None:
                g[l] = set()
            g[l].add(lid)
    return g


def edge_lights(g):
    edge = []
    for lid, lights in g.items():
        if len(lights) == 2 or len(lights) == 3:
            edge.append(lid)
        elif len(lights) != 4:
            raise Exception(f'Woops light {lid} connected to {lights}')
    return edge

def part1(instructions):
    import math

    g = to_graph(instructions)
    edge = edge_lights(g)

    depth = {}
    
    def mark(eid):
        seen = set()
        q = [(eid, 0)]

        while len(q):
            light, dep = q[0]
            q = q[1:]
            if light in seen:
                continue
            seen.add(light)

            depth[light] = min(dep, depth.get(light, math.inf))

            for ll in g[light]:
                q.append((ll, dep+1))
    
    for eid in edge:
        mark(eid)

    depths = sorted(depth.items(), key=lambda k: k[1], reverse=True)
    return depths[0][0]


def bfs_path(a, b, g, ignore):
    q = [(a, [])]
    seen = set()
    while q:
        id, path = q[0]
        q = q[1:]
        if id in seen or id in ignore:
            continue
        seen.add(id)
        if id == b:
            return path + [id]
        for ll in g[id]:
            q.append((ll, path + [id]))

def corners(edge, g):
    corners = []
    for e in edge:
        if len(g[e]) == 2:
            corners.append(e)
    return corners


def dist(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def rot_90(p):
    return (
        -p[1],
        p[0]
    )

def slope(p1, p2):
    if p1[0] - p2[0] == 0:
        return 'vert'
    return (p2[1] - p1[1])/(p2[0] - p1[0])

def parallel(s1, s2):
    s1_slope = slope(*s1)
    s2_slope = slope(*s2)
    return s1_slope == s2_slope

def check_congruent(a, b):
    a11, a12, a23 = dist(a[0], a[1]), dist(a[0], a[2]), dist(a[1], a[2])
    b11, b12, b23 = dist(b[0], b[1]), dist(b[0], b[2]), dist(b[1], b[2])

    if not ( a11 == b11 and a12 == b12 and a23 == b23 ):
        return False
    if not ( parallel((a[0], a[1]), (b[0], b[1])) and \
           parallel((a[0], a[2]), (b[0], b[2])) and \
           parallel((a[1], a[2]), (b[1], b[2]))):
           return False
    dx, dy = a[0][0] - b[0][0], a[0][1] - b[0][1]
    return a[1] == (b[1][0] + dx, b[1][1] + dy) and a[2] == (b[2][0] + dx, b[2][1] + dy)


def print_triangle(t):
    minx, maxx = min(p[0] for p in t), max(p[0] for p in t)
    miny, maxy = min(p[1] for p in t), max(p[1] for p in t)
    for y in range(miny, maxy+1):
        for x in range(minx, maxx + 1):
            if (x, y) in t:
                print('*')
            else:
                print(' ', end='')
        print()

def part2(instructions):
    import math
    g = to_graph(instructions)
    edge = edge_lights(g)
    a,b,c,d = corners(edge, g)
    # now we need to find two perpedicular edges
    ab = bfs_path(a, b, g, set())
    ac = bfs_path(a, c, g, set())
    ad = bfs_path(a, d, g, set())
    xx, yy = list(sorted((ab, ac, ad), key=lambda k: len(k)))[0:2]

    coord = {}

    def mark_dim(eid, dim):
        seen = set()
        q = [(eid, 0)]

        while len(q):
            light, dep = q[0]
            q = q[1:]
            if light in seen:
                continue
            seen.add(light)

            if coord.get(light) is None:
                coord[light] = {}
            if coord[light].get(dim) is None:
                coord[light][dim] = math.inf
            coord[light][dim] = min(dep, coord[light][dim])

            for ll in g[light]:
                q.append((ll, dep+1))

    for x in xx:
        mark_dim(x, 'x')
    for y in yy:
        mark_dim(y, 'y')
    print(len(xx), len(yy))

    print(coord[1], coord[2], coord[3])
    t1 = (47,30)
    t2 = (29,59)
    t3 = (56,35)

    # test input
    # t1 = (11,20)
    # t2 = (10,22)
    # t3 = (12,20)

    p1 = (coord[1]['x'], coord[1]['y'])
    p2 = (coord[2]['x'], coord[2]['y'])
    p3 = (coord[3]['x'], coord[3]['y'])
    r = (coord[2026]['x'], coord[2026]['y'])
    # r = (coord[7]['x'], coord[7]['y']) # test input

    print(p1, p2, p3)
    # check the scaling
    scale = dist(t1, t2)/dist(p1, p2)
    print('Scale:', scale)
    print('Ref triangle ---')
    print_triangle((t1, t2, t3))
    print('----')
    c1, c2, c3 = p1, p2, p3
    for i in range(4):
        print(' - checking:')
        print_triangle((c1, c2, c3))
        if check_congruent((t1, t2, t3), (c1, c2, c3)):
            dx = c1[0] - t1[0]
            dy = c1[1] - t1[1]
            print('found!')
            return f'{r[0] - dx},{r[1] - dy}'
        c1, c2, c3, r = rot_90(c1), rot_90(c2), rot_90(c3), rot_90(r)
    # or maybe it's flipped - flip by x
    gs = len(xx)
    print('Grid size:', gs, xx)
    c1, c2, c3, r = (
        (gs - p1[0] - 1, p1[1]),
        (gs - p2[0] - 1, p2[1]),
        (gs - p3[0] - 1, p3[1]),
        (gs - r[0]- 1, r[1]),
    )
    for i in range(4):
        print(' - checking:')
        print_triangle((c1, c2, c3))
        if check_congruent((t1, t2, t3), (c1, c2, c3)):
            dx = c1[0] - t1[0]
            dy = c1[1] - t1[1]
            return f'{r[0] - dx},{r[1] - dy}'
        c1, c2, c3, r = rot_90(c1), rot_90(c2), rot_90(c3), rot_90(r) 

    # flip by y
    c1, c2, c3 = (
        (p1[0], gs - p1[1] - 1),
        (p2[0], gs - p2[1] - 1),
        (p3[0], gs - p3[1] - 1),
        (r[0], gs - r[1]- 1),
    )
    for i in range(4):
        print(' - checking:')
        print_triangle((c1, c2, c3))
        if check_congruent((t1, t2, t3), (c1, c2, c3)):
            dx = c1[0] - t1[0]
            dy = c1[1] - t1[1]
            return f'{r[0] - dx},{r[1] - dy}'
        c1, c2, c3, r = rot_90(c1), rot_90(c2), rot_90(c3), rot_90(r)

    # flip by x and y
    c1, c2, c3 = (
        (gs - p1[0] - 1, gs - p1[1] - 1),
        (gs - p2[0] - 1, gs - p2[1] - 1),
        (gs - p3[0] - 1, gs - p3[1] - 1),
        (gs - r[0]- 1, gs - r[1] - 1),
    )
    for i in range(4):
        print(' - checking:')
        print_triangle((c1, c2, c3))
        if check_congruent((t1, t2, t3), (c1, c2, c3)):
            dx = c1[0] - t1[0]
            dy = c1[1] - t1[1]
            return f'{r[0] - dx},{r[1] - dy}'
        c1, c2, c3, r = rot_90(c1), rot_90(c2), rot_90(c3), rot_90(r)

print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))