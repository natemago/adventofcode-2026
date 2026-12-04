def read_input(inpf):
    with open(inpf) as f:
        return [line.strip() for line in f if line.strip()]


def min_instr(barcode):
    for i in range(1, len(barcode) + 1):
        cols = {}
        good = True
        for j, b in enumerate(barcode):
            if b == '?':
                continue # skip, it's fine
            if cols.get(j%i) is None:
                cols[j%i] = b
            else:
                if b != cols[j%i]:
                    good = False
                    break
        if good:
            return i
    raise Exception('NOPE')


def part1(barcodes):
    total = 0
    for b in barcodes:
        total += min_instr(b)
    return total


def part2(barcodes):
    giant_barcode = ''.join(barcodes)
    return min_instr(giant_barcode)
    

print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))
