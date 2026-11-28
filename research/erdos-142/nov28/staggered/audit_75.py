"""Independently replay the last candidates of check_75 and the averaging bound."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path
import sys
from audit_ceiling import affine_images, core, encoded


# Use a different coordinate order and look for an endpoint by reflection
# about a proposed middle. The C++ checker builds middles from endpoint pairs.
MODULI = (5, 5, 5, 3)
POINTS = tuple(product(*(range(n) for n in MODULI)))
INDEX = {p: i for i, p in enumerate(POINTS)}


def reflections():
    return [
        tuple(INDEX[tuple((2*b-a) % n for b, a, n in zip(middle, first, MODULI))]
              for first in POINTS)
        for middle in POINTS
    ]


def sampled_points(masks):
    if len(masks) != 6:
        raise ValueError("Each row must have six colour masks")
    points = set()
    for g in range(3):
        a, b = masks[2*g:2*g+2]
        if a & b or min(a, b) < 0 or max(a, b) >= (1 << 25) or (a | b).bit_count() != 15:
            raise ValueError("Invalid pair of colour masks")
        for h in range(25):
            for t, band in enumerate((a, a, b, b)):
                if band >> h & 1:
                    points.add(INDEX[(h % 5, h // 5, t, g)])
    assert len(points) == 90
    return points


def final_size(active, reflected):
    while active:
        following = set()
        for middle in active:
            partners = reflected[middle]
            for first in active:
                if first != middle and partners[first] in active:
                    following.add(middle)
                    break
        if following == active:
            break
        active = following
    return len(active)


def single_grid_audit(path):
    """Enumerate ten-point complements, then test all colour assignments."""
    all_sites = (1 << 25) - 1
    lines = [tuple(i+5*((d*i+b) % 5) for i in range(5))
             for d, b in product(range(5), repeat=2)]
    lines += [tuple(range(x, 25, 5)) for x in range(5)]
    line_masks = [sum(1 << i for i in line) for line in lines]
    seen, representatives, support_count = set(), [], 0
    for holes in combinations(range(25), 10):
        deleted = sum(1 << i for i in holes)
        if not all(mask & deleted for mask in line_masks):
            continue
        support_count += 1
        support = all_sites ^ deleted
        if support in seen:
            continue
        orbit = set(affine_images([i for i in range(25) if support >> i & 1]))
        seen.update(orbit)
        representatives.append(min(orbit))
    assert len(representatives) == 26 and support_count == len(seen) == 252600

    bands = ((0, 1), (2, 3))
    forbidden = set()
    for states in product((-1, 0, 1), repeat=5):
        points = [(x, 0, t) for x, c in enumerate(states) if c >= 0 for t in bands[c]]
        if core(points, 5):
            forbidden.add(states)
    assert all(s in forbidden for s in product((0, 1), repeat=5))

    candidates = set()
    for support in representatives:
        sites = [i for i in range(25) if support >> i & 1]
        rank = {q:i for i, q in enumerate(sites)}
        four_lines = [tuple(rank.get(i, -1) for i in line) for line in lines
                      if sum(i in rank for i in line) == 4]
        for prefix in product((0, 1), repeat=14):
            colours = prefix + (0,)
            if any(tuple(colours[i] if i >= 0 else -1 for i in row) in forbidden
                   for row in four_lines):
                continue
            if core(encoded(sites, colours, bands), 5):
                continue
            if core(encoded(sites, colours, (range(2, 7), range(9, 14))), 16):
                continue
            second = sum(1 << q for q, c in zip(sites, colours) if c)
            candidates.add((support ^ second, second))
    expected = {tuple(map(int, line.split())) for line in path.read_text().splitlines()}
    assert candidates == expected and len(candidates) == 111
    print("Independent one-grid enumeration: 252600 supports, 26 support orbits, 111 candidates.",
          flush=True)


def check_line_table(path):
    """Verify every table entry using endpoint reflection and affine symmetry."""
    table = path.read_bytes()
    n = 3**5
    assert len(table) == n**3
    seen = bytearray(len(table))
    coords = tuple(product(range(5), range(5), range(3)))
    index = {p:i for i, p in enumerate(coords)}
    reflected = [[index[((2*y-x) % 5, (2*b-a) % 5, (2*j-i) % 3)]
                  for x, a, i in coords] for y, b, j in coords]
    words = [tuple((code // 3**i) % 3 for i in range(5)) for code in range(n)]
    at = [[{index[(x, t, g)] for x, c in enumerate(word) if c
            for t in (2*c-2, 2*c-1)} for word in words] for g in range(3)]
    maps = []
    for scale, shift, flip in product(range(1, 5), range(5), (False, True)):
        maps.append([sum((3-c if flip and c else c)*3**((scale*i+shift) % 5)
                         for i, c in enumerate(word)) for word in words])
    orbits = 0
    for a in range(n):
        for b in range(a, n):
            for c in range(b, n):
                if seen[(a*n+b)*n+c]:
                    continue
                orbits += 1
                allowed = final_size(at[0][a] | at[1][b] | at[2][c], reflected) == 0
                for m in maps:
                    for x, y, z in permutations((m[a], m[b], m[c])):
                        key = (x*n+y)*n+z
                        if table[key] != allowed:
                            raise AssertionError(f"Incorrect line table entry: {(x,y,z)}")
                        seen[key] = 1
    assert orbits == 61578 and all(seen)
    print(f"Independent line replay: all {len(seen)} entries, {orbits} symmetry classes.", flush=True)


def check_averaging():
    plane = tuple(product(range(3), repeat=2))
    lines = {
        frozenset(((x+i*dx) % 3, (y+i*dy) % 3) for i in range(3))
        for x, y in plane for dx, dy in plane if (dx, dy) != (0, 0)
    }
    assert len(lines) == 12
    assert all(any(line <= set(five) for line in lines) for five in combinations(plane, 5))
    square = {(0, 0), (0, 1), (1, 0), (1, 1)}
    assert all(not line <= square for line in lines)
    density = Fraction(4*15 + 5*14, 9*25)
    assert density == Fraction(26, 45)
    assert Fraction(9,32)*density == Fraction(13,80)
    assert Fraction(9,32)*Fraction(44,75) == Fraction(33,200)
    # 99/70 is a strict upper bound for sqrt(2).
    rho_low = (17 - 6*Fraction(99,70))/28
    assert Fraction(99,70)**2 > 2
    assert (Fraction(29,100)*density)**2 < rho_low**3
    return density


def audit(seed_path, path):
    single_grid_audit(seed_path)
    check_line_table(Path(str(path) + ".lines.bin"))
    reflected = reflections()
    sizes = Counter()
    with path.open() as candidates:
        for line in candidates:
            masks = tuple(map(int, line.split()))
            size = final_size(sampled_points(masks), reflected)
            if size == 0:
                raise AssertionError(f"An empty core survived: {masks}")
            sizes[size] += 1
    if sum(sizes.values()) != 1034836:
        raise ValueError("Expected 1034836 marked finalists for the sixteenth-grid input")
    density = check_averaging()
    print(f"{sum(sizes.values())} marked configurations, all with nonempty cores.")
    print(f"Smallest core {min(sizes)}. Largest core {max(sizes)}.")
    print(f"Maximum saturated cosets in the 3-by-3 plane: 4. Area bound {density}.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 audit_75.py tables/survivors15_at_16.txt finalists.txt")
    audit(Path(sys.argv[1]), Path(sys.argv[2]))
