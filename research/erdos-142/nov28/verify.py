"""Check the finite construction using direct integer coordinates and Python's standard library."""
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def distinct_rows(values, name):
    require(values and all(type(x) is int and x >= 0 for x in values), name + " contains an invalid coordinate")
    require(values == sorted(set(values)), name + " must be strictly increasing")


def check_free(values, name):
    choices = set(values)
    for a, b in combinations(values, 2):
        if 2*b-a in choices:
            raise ValueError(f"{name} contains the progression {a}, {b}, {2*b-a}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream-certificate", type=Path, help="also compare the W36 digits to Anderson's pinned input")
    args = parser.parse_args()
    w = json.loads((ROOT / "witness.json").read_text())
    m, D, H, T = (w[k] for k in ("modulus", "residues", "high", "center"))
    require((m, w["exponent"], w["first"], w["last"]) == (3889, [599,400], 555337, 556122), "unexpected theorem parameters")
    for xs, label in ((D,"D"), (H,"H"), (T,"T")):
        distinct_rows(xs, label)
    require((len(D),len(H),len(T)) == (216,2572,575) and 0 < D[0] and D[-1] < m, "digit or row count")
    check_free(H,"H")
    check_free(T,"T")
    digits = set(D) | {0}
    for a in digits:
        for b in digits:
            c = (2*b-a) % m
            if c in digits:
                require(a == b == c or (b == 0 and a+c == m), f"unexpected modular progression {a}, {b}, {c}")
    rows = set(H)
    for t in T:
        for a in H:
            require(2*t-1-a not in rows, f"carry creates a midpoint on exceptional row {t}")
    # Enumerate every integer separately to check size, coordinates and largest value.
    points = {m*h+d+1 for h in H for d in D} | {m*t+1 for t in T}
    require(len(points) == w["size"] == 556127 and min(points) >= 1, "cardinality or lower bound")
    require(max(points) == w["width"] == 400380329, "upper bound")
    require(max(points)**400 <= w["first"]**599 and w["last"] <= len(points), "integer power bound")
    if args.upstream_certificate:
        raw = args.upstream_certificate.read_bytes()
        require(hashlib.sha256(raw).hexdigest() == "6fcc3d60ea6a9a2581fc3fced8b49f69eb665faa28d061af0247aee5605031bb", "unexpected upstream file")
        require(json.loads(raw)["modular"]["W36"] == {"m":m,"points":D}, "W36 differs")
    print(f"Checked all {len(points):,} distinct points, smallest {min(points):,}, largest {max(points):,}.")
    print("The modular, ordinary and carry checks exclude every nonconstant three-term progression.")
    print("All 786 sizes from 555,337 through 556,122 satisfy the 599/400 bound.")


if __name__ == "__main__":
    main()
