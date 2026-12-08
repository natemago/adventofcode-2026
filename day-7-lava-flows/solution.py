import re

def read_input(inpf):
    with open(inpf) as f:
        instructions = []
        for line in f:
            line = line.strip()
            if not line:
                continue
            m = re.match(r'(?P<location>[^\d]+)\sis\sat\s(?P<X>-{0,1}\d+),(?P<Y>-{0,1}\d+)', line)
            if m:
                location = m.group('location')
                x = int(m.group('X'))
                y = int(m.group('Y'))
                instructions.append(('at', location, (x,y)))
                continue
            m = re.match(r'(?P<location>[^\d]+)\sis\sbetween\s(?P<loc1>[^\d]+)\sand\s(?P<loc2>[^\d]+)', line)
            if m:
                location = m.group('location')
                loc1 = m.group('loc1')
                loc2 = m.group('loc2')
                instructions.append(('between', location, (loc1,loc2)))
                continue
            m = re.match(r'(?P<location>[^\d]+)\sis\s(?P<X>[+-]{0,1}\d+),(?P<Y>[+-]{0,1}\d+)\sfrom\s(?P<loc1>[^\d]+)', line)
            if m:
                location = m.group('location')
                x = int(m.group('X'))
                y = int(m.group('Y'))
                loc1 = m.group('loc1')
                instructions.append(('offset', location, (x, y), loc1))
                continue
            raise Exception(f'Unknown instruction: {line}')
        return instructions


class Location:

    def __init__(self, instr):
        self.instr = instr
        self.pos = None
        self.settled = False
        self.type = instr[0] if instr else None
        self.loc1 = None
        self.loc2 = None
        self.deduce_from = []
    
    def settle(self, locations):
        if self.settled:
            return True
        if self.instr is None:
            return False
        if self.instr[0] == 'at':
            self.pos = self.instr[2]
            self.settled = True
            return True
        if self.instr[0] == 'between':
            loc1, loc2 = self.instr[2]
            loc1, loc2 = locations[loc1], locations[loc2]
            loc1.settle(locations)
            loc2.settle(locations)
            self.loc1 = loc1
            self.loc2 = loc2
            if loc1.settled and loc2.settled:
                self.pos = (
                    (loc1.pos[0] + loc2.pos[0])//2,
                    (loc1.pos[1] + loc2.pos[1])//2,
                )
                self.settled = True
                return True
            l1, l2 = self.instr[2]
            #print(f'{self.instr[1]} not settled because {l1} is {loc1.settled} and {l2} is {loc2.settled}')
            return False
        if self.instr[0] == 'offset':
            loc1 = locations[self.instr[3]]
            dx,dy = self.instr[2]
            loc1.settle(locations)
            self.loc1 = loc1
            if loc1.settled:
                self.pos = (loc1.pos[0] + dx, loc1.pos[1] + dy)
                self.settled = True
                return True
            #print(f'{self.instr[1]} not settled because {self.instr[3]} is {loc1.settled}')
            return False
        
        if self.instr[0] == 'edge':
            # This is the inverse case of location in between 2 other location
            # in this case we solve for the edge:
            # L1    I      L2
            # I = (L1 + L2) // 2 => L1 = 2*I - L2
            i, l2 = self.instr[2]
            i, l2 = locations[i], locations[l2]
            i.settle(locations)
            l2.settle(locations)

            if i.settled and l2.settled:
                self.pos = (
                    2*i.pos[0] - l2.pos[0],
                    2*i.pos[1] - l2.pos[1],
                )
                self.settled = True
                return True
            return False

        raise Exception(f'Invalid location instruction: {self.instr}')
    
        


def to_locations(instructions, deduce=False):
    locations = {}
    for instr in instructions:
        locations[instr[1]]  = Location(instr)
    for instr in instructions:
        if instr[0] == 'between':
            l1, l2 = instr[2]
            if l1 not in locations:
                locations[l1] = Location(instr=None)
            if l2 not in locations:
                locations[l2] = Location(instr=None)
            locations[l1].deduce_from.append(instr[1])
            locations[l2].deduce_from.append(instr[1])
        elif instr[0] == 'offset':
            l1 = instr[3]
            if l1 not in locations:
                locations[l1] = Location(instr=None)
            locations[l1].deduce_from.append(instr[1])
    return locations


def part1(instructions):
    locations = to_locations(instructions)
    for loc in locations.values():
        loc.settle(locations)
    shovel = locations['SHOVEL']
    return f'{shovel.pos[0]},{shovel.pos[1]}'


def part2(instructions):
    locations = to_locations(instructions)
    for loc in locations.values():
        loc.settle(locations)
    while True:
        to_deduce = []
        for l, loc in locations.items():
            if not loc.settled:
                to_deduce.append(l)
        print('To deduce:', len(to_deduce))
        for l in to_deduce:
            #print(f'{l} can be deduced from: {locations[l].deduce_from}')
            if not locations[l].deduce_from:
                print(l, 'cannot be deduced')
                if locations[l].instr is not None:
                    print(' > but it can be calculated')
                else:
                    print(' > and CANNOT be even calculated')
                    raise Exception('oh no')
            else:
                # let's try deducing some
                loc = locations[l]
                for dll in locations[l].deduce_from:
                    dl = locations[dll]
                    if dl.settled:
                        print('We can deduce ', l, ' from ', dll)
                        dx, dy = dl.instr[2]
                        if dl.type == 'offset':
                            loc.pos = (
                                dl.pos[0] - dx,
                                dl.pos[1] - dy,
                            )
                            loc.settled = True
                            print(l, ' is now calculated (offset).')
                            break
                        elif dl.type == 'between':
                            a, b = dl.instr[2]
                            e = a if a != l else b
                            e = locations[e]
                            if e.settled:
                                loc.pos = (
                                    2*dl.pos[0] - e.pos[0],
                                    2*dl.pos[1] - e.pos[1],
                                )
                                loc.settled = True
                                print(l, ' is now calculated (between).')
                                break
        for loc in locations.values():
            loc.settle(locations)
        print('There were', len(to_deduce), 'in this cycle')
        print('Is X found:', locations['X'].settled)
        input('[enter] for next cycle...')

    


print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))