"""Independent standard-library replay of the 16-column exclusion.

Uses successive full rounds of deletion and literal unordered pairs. It reads no
C++ tables. Complements of size nine are used for the support enumeration.
"""
from itertools import combinations, product


def core(points, modulus):
    active = set(points)
    while active:
        middles = set()
        for (x,y,t), (u,v,w) in combinations(active,2):
            a = 3*(x+u) % 5
            b = 3*(y+v) % 5
            total = t+w
            if modulus == 5:
                middles.add((a,b,3*total % 5))
            elif total % 2 == 0:
                z = total//2 % (modulus//2)
                middles.add((a,b,z))
                middles.add((a,b,z+modulus//2))
        retained = active & middles
        if retained == active:
            return True
        active = retained
    return False


def encoded(sites, colours, bands):
    return [(p%5,p//5,t) for j,p in enumerate(sites) for t in bands[colours[j]]]


def affine_images(points):
    for a,b,c,d in product(range(5),repeat=4):
        if (a*d-b*c) % 5 == 0:
            continue
        vectors = [((a*(i%5)+b*(i//5))%5,(c*(i%5)+d*(i//5))%5) for i in points]
        for e,f in product(range(5),repeat=2):
            yield sum(1 << ((x+e)%5 + 5*((y+f)%5)) for x,y in vectors)


def audit():
    universe = (1<<25)-1
    line_sites = [tuple(5*((slope*x+b)%5)+x for x in range(5))
                  for slope,b in product(range(5),repeat=2)]
    line_sites += [tuple(range(x,25,5)) for x in range(5)]
    line_masks = [sum(1 << p for p in line) for line in line_sites]
    fifths = ((0,1),(2,3))
    sixteenths = (range(2,7),range(9,14))

    forbidden = set()
    for colours in product((-1,0,1),repeat=5):
        points = [(x,0,t) for x,c in enumerate(colours) if c >= 0 for t in fifths[c]]
        if core(points,5):
            forbidden.add(colours)
    assert all(colours in forbidden for colours in product(range(2),repeat=5))

    seen = set()
    representatives = []
    count = 0
    for holes in combinations(range(25),9):
        hole_mask = sum(1 << p for p in holes)
        if not all(line & hole_mask for line in line_masks):
            continue
        count += 1
        support = universe ^ hole_mask
        if support in seen:
            continue
        sites = tuple(i for i in range(25) if support >> i & 1)
        representatives.append(sites)
        seen.update(affine_images(sites))

    assert len(representatives) == 6 and count == len(seen) == 28375
    passed_lines = passed_fifths = passed_sixteenths = 0
    for sites in representatives:
        rank = {p:j for j,p in enumerate(sites)}
        four_lines = [[rank.get(p,-1) for p in line] for line in line_sites
                      if sum(p in rank for p in line) == 4]
        for first in product(range(2),repeat=15):
            colours = first + (0,)
            if any(tuple(colours[j] if j>=0 else -1 for j in line) in forbidden
                   for line in four_lines):
                continue
            passed_lines += 1
            if core(encoded(sites,colours,fifths),5):
                continue
            passed_fifths += 1
            if core(encoded(sites,colours,sixteenths),16):
                continue
            passed_sixteenths += 1
    assert (passed_lines,passed_fifths,passed_sixteenths) == (295,5,0)
    print("Independent 16-column replay: 28375 line-free supports, 6 affine orbits.")
    print("Survivors after line, fifth-height, sixteenth-height tests:",295,5,0)


if __name__ == "__main__":
    audit()
