"""Test all translates and band swaps of the certified pattern on three grids."""

from itertools import combinations_with_replacement, product
from pathlib import Path
import json


# Coordinates are the order-three grid label, two fifth-grid coordinates,
# and the translated fifth-height index. All four factors have odd order.
MODULI = (3, 5, 5, 5)
POINTS = list(product(*(range(n) for n in MODULI)))
INDEX = {point: i for i, point in enumerate(POINTS)}


def reflection_table():
    """For each middle point and first endpoint, look up the second endpoint."""
    return [
        [INDEX[tuple((2*m - p) % n for m, p, n in zip(middle, endpoint, MODULI))]
         for endpoint in POINTS]
        for middle in POINTS
    ]


def pattern(rows, grid, dx, dy, swap):
    active = set()
    for row in rows:
        x, y = row["point"]
        second_band = (row["band"] == "B") ^ swap
        for time in ((2, 3) if second_band else (0, 1)):
            active.add(INDEX[grid, (x+dx) % 5, (y+dy) % 5, time])
    assert len(active) == 30
    return active


def core_size(active, reflection, kill_thirds):
    while active:
        retained = set()
        for middle in active:
            partners = reflection[middle]
            for first in active:
                if first == middle:
                    continue
                other = partners[first]
                if other not in active:
                    continue
                # When the horizontal map kills the chosen third-turn, a pair
                # that differs only in the grid label need not have positive cost.
                if kill_thirds and POINTS[first][1:] == POINTS[other][1:]:
                    continue
                retained.add(middle)
                break
        if retained == active:
            break
        active = retained
    return len(active)


def run(rows, reflection, kill_thirds):
    fixed = pattern(rows, 0, 0, 0, False)
    choices = list(product(range(5), range(5), (False, True)))
    first = [pattern(rows, 1, *choice) for choice in choices]
    second = [pattern(rows, 2, *choice) for choice in choices]
    survivors, total, smallest = [], 0, 90
    # Negating the order-three grid coordinate interchanges the two outer grids.
    for i, j in combinations_with_replacement(range(len(choices)), 2):
        size = core_size(fixed | first[i] | second[j], reflection, kill_thirds)
        total += 1 if i == j else 2
        smallest = min(smallest, size)
        if size == 0:
            survivors.append((choices[i], choices[j]))
            if i != j:
                survivors.append((choices[j], choices[i]))
    assert total == 2500
    return survivors, smallest


if __name__ == "__main__":
    certificate = Path(__file__).with_name("fifteen-columns.json")
    rows = json.loads(certificate.read_text())["rows"]
    reflect = reflection_table()
    survivors, minimum = run(rows, reflect, False)
    assert not survivors and minimum == 87
    print("Injective on the three grids: 0 survivors out of 2500, smallest core 87/90.")
    survivors, minimum = run(rows, reflect, True)
    assert survivors == [((0, 0, False), (0, 0, False))] and minimum == 0
    print("When the third-turn is killed: only the three identical copies survive.")
