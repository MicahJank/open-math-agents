"""Check the uniform, all-real-height certificate on 15 sites of the fifth grid."""
import json
from itertools import combinations
from pathlib import Path


def read_rows():
    certificate = json.loads(Path(__file__).with_name("fifteen-columns.json").read_text())
    assert certificate["horizontal_modulus"] == 5 and certificate["height_denominator"] == 64
    rows = {}
    for row in certificate["rows"]:
        point = tuple(row["point"])
        assert len(point) == 2 and all(isinstance(i, int) and 0 <= i < 5 for i in point)
        assert point not in rows and row["band"] in ("A", "B")
        values = row["values"]
        assert len(values) == 19 and all(isinstance(v, int) for v in values)
        start = 7 if row["band"] == "A" else 35
        rows[point] = start, values
    assert len(rows) == 15
    return rows


def verify(rows):
    minimum_curvature = min(
        values[i-1] + values[i+1] - 2*values[i]
        for _, values in rows.values() for i in range(1,18)
    )
    assert minimum_curvature >= 0
    cross_gaps = []
    for x, z in combinations(rows, 2):
        y = tuple(3*(a+b) % 5 for a,b in zip(x,z))
        if y not in rows:
            continue
        start_x, fx = rows[x]
        start_z, fz = rows[z]
        start_y, fy = rows[y]
        for carry in (-64,0,64):
            # This carry needs a triple in the original OPEN bands. A carry whose
            # only point is a tangency of their boundaries has no inequality.
            sums_low = max(start_x + start_z, 2*start_y - carry)
            sums_high = min(start_x + start_z + 36, 2*start_y + 36 - carry)
            if sums_low >= sums_high:
                continue
            for i, value_x in enumerate(fx):
                for j, value_z in enumerate(fz):
                    twice_y = start_x + i + start_z + j + carry - 2*start_y
                    if 0 <= twice_y <= 36:
                        # Twice the linearly interpolated midpoint value.
                        twice_value = fy[twice_y//2] + fy[(twice_y+1)//2]
                        cross_gaps.append(value_x + value_z - twice_value)
    assert len(cross_gaps) == 9347 and min(cross_gaps) == 960
    return minimum_curvature, min(cross_gaps), len(cross_gaps)


if __name__ == "__main__":
    rows = read_rows()
    curvature, gap, checks = verify(rows)
    print(f"{len(rows)} sites, minimum knot curvature {curvature}.")
    print(f"{checks} cross-column knot checks, smallest certified gap {gap}.")
