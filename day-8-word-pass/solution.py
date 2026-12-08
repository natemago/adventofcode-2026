def read_input(inpf):
    with open(inpf) as f:
        seed = f.readline().strip().removeprefix('Seed:').strip()
        start = int(f.readline().strip().removeprefix('Password start:').strip())
        length = int(f.readline().strip().removeprefix('Password length:').strip())
        return (seed, start, length)


def generate_string(seed, m):
    s = seed
    n = 1
    i = 0
    while len(s) < m:
        s = s + s[i:i+n][::-1]
        n += 1
        i += 1
    return s

def part1(seed, start, length):
    s = generate_string(seed, start + length)
    
    return s[start-1:start+length-1]

def part2(seed, start, length):
    import math
    start += 100000000000000

    def l(n):
        return n*(n+1)//2 + len(seed)



    n = int(math.sqrt(2*(start + len(seed))))
    print('N approx:', n)

    n = n - 5 # look from a bit bellow
    p = None
    e = None
    while True:
        if l(n) <= start:
            p = n
        print(n, l(n), '<=', start,'and', l(n+1), '>=', start+length)
        if l(n+1) > (start + length):
            e = n+1
            break
        n += 1
    print('start=', start, '; end=', start+length, '; length=', length)
    print('p=', p, 'at', l(p))
    print('e=', e, 'at', l(e))
    assert l(p)<=start and l(e) >= (start+length)

    # now that we have these, we need to generate a string with at least ((e-p) + 1)*e long so we can execute steps p, p+1,.., e-1, e, e+1
    s = generate_string(seed, ((e-p)+1)*e)
    print('len(s)=', len(s))
    
    # now we need to execute step p through e
    # at step p we get substring from (p-1) up to (p-1) + p, then reverse it
    res = ''
    for i in range(p, e+1):
        res += s[(i-1):(i+i-1)][::-1]

    start_offset = start - l(p-1) - 1
    return res[start_offset:start_offset+length] 



print('Part 1:', part1(*read_input('input')))
print('Part 2:', part2(*read_input('input')))
