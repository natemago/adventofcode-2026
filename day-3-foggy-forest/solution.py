def read_input(inpf):
    with open(inpf) as f:
        trees = set()
        for y, line in enumerate(f):
            for x, c in enumerate(line.strip()):
                if c == '#':
                    trees.add((x, y))
        return trees

def check_square(tl, br, trees:set):
    tr = (br[0], tl[1])
    bl = (tl[0], br[1])

    square = (tl, tr, bl, br)
    #print(square)

    if tl in trees and br in trees and tr in trees and bl in trees:
        #print('::sq->', square)
        return square
    return None


def check_square_2(a, b, trees):
    ax, ay = a
    bx, by = b
    dx = a[0] - b[0]
    dy = a[1] - b[1]

    d = (ax + dy, ay - dx)
    c = (bx + dy, by - dx)
    # symmetric other square
    d1 = (ax - dy, ay + dx)
    c1 = (bx - dy, by + dx)

    # now check the two squares if they actually exist in the set
    square1 = (a,b,c,d)
    square2 = (a,b,c1,d1)

    exists = []
    if a in trees and b in trees and c in trees and d in trees:
        exists.append(square1)
    if a in trees and b in trees and c1 in trees and d1 in trees:
       exists.append(square2)
    
    return exists

def canonical_square(square):
    return tuple(sorted(square))


def part1(trees):
    squares = set()
    max_x = max([p[0] for p in trees])
    max_y = max([p[1] for p in trees])
    for p in trees:
        brx = p[0] + 1
        bry = p[1] + 1
        while brx <= max_x and bry <= max_y:
            square = check_square(p, (brx, bry), trees)
            if square:
                squares.add(square)
            brx += 1
            bry += 1
    return len(squares)


def part2(trees):
    squares = set()
    trees_list = list(trees)
    for i, a in enumerate(trees_list[:-1]):
        for b in trees_list[i+1:]:
            ss = check_square_2(a, b, trees)
            for square in ss:
                cs = canonical_square(square)
                squares.add(cs)
    return len(squares)


print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))