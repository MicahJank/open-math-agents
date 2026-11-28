"""Enclose all translated fifth-grid masks of the signed polygon using rational intervals.

Run check_grids first to produce the two binary tables. NumPy is used for Boolean
arrays and exact integer bit masks. All coordinates and all bound comparisons are
exact fractions. The 640 by 640 grid encloses whole cells, including cells that
intersect a seam.
"""
import argparse
from fractions import Fraction
from math import isqrt
from pathlib import Path

import numpy as np


class Interval:
    def __init__(self, low, high=None):
        self.low = Fraction(low)
        self.high = Fraction(low if high is None else high)
        assert self.low <= self.high

    @staticmethod
    def of(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __add__(self, other):
        other = self.of(other)
        return Interval(self.low + other.low, self.high + other.high)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.of(other))

    def __rsub__(self, other):
        return self.of(other) - self

    def __mul__(self, other):
        other = self.of(other)
        products = [a*b for a in (self.low,self.high) for b in (other.low,other.high)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.of(other)
        assert other.low * other.high > 0
        return self * Interval(1/other.high, 1/other.low)

    def __rtruediv__(self, other):
        return self.of(other) / self

    def smaller(self, other):
        other = self.of(other)
        return Interval(min(self.low,other.low), min(self.high,other.high))

    def larger(self, other):
        other = self.of(other)
        return Interval(max(self.low,other.low), max(self.high,other.high))


scale = 10**15
root_floor = isqrt(2*scale**2)
assert root_floor**2 < 2*scale**2 < (root_floor+1)**2
sqrt_two = Interval(Fraction(root_floor,scale), Fraction(root_floor+1,scale))
half = Fraction(1,2)
h = sqrt_two/3
b = 1/(2*h)
R = 2*(1+h)/7
G = R/2
V = (3-4*h)/7
J = (10*h-4)/7
U = (J+V)/2
rho = (17-6*sqrt_two)/28


def bands(s):
    # The signed polygon parameters and the factor 1/2 in v follow the
    # published code linked in StaggeredLayers.md.
    def right(u):
        return b*(1-R)*u

    def left(u):
        return half-b*R+b*R*u

    if s.high <= half:
        return [(-left(s).smaller(half-right(s)), right(s), True)]
    assert s.low >= half
    u = s-half
    if u.low >= R.high:
        return []
    whole_height = u.high <= R.low
    f = b*(U-u).larger(0)
    g = b*(G-u).larger(0)
    v = b*(V-u).larger(0)/2
    return [
        (right(u), half-left(u)-f.larger(v), whole_height),
        (right(u)-half+g, -left(u)-v, whole_height)
    ]


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -floor(-x)


def cell_bounds(m):
    n = 5*m
    inside = np.zeros((n,n),dtype=bool)
    possible = np.zeros_like(inside)
    for col in range(n):
        s = Interval(Fraction(col,n), Fraction(col+1,n))
        for low, high, whole_height in bands(s):
            for j in range(floor(low.low*n), ceil(high.high*n)):
                possible[col,j%n] = True
            if whole_height:
                for j in range(ceil(low.high*n), floor(high.low*n)):
                    inside[col,j%n] = True
    assert (inside <= possible).all()
    assert Fraction(int(inside.sum()),n*n) <= rho.low <= rho.high <= Fraction(int(possible.sum()),n*n)
    return inside, possible


def configurations(grid,m):
    out = np.zeros((m,m),dtype=np.uint32)
    for x in range(5):
        for y in range(5):
            square = grid[x*m:(x+1)*m, y*m:(y+1)*m]
            out |= square.astype(np.uint32) << (x + 5*y)
    return out


def possible_frequencies(inner,outer,tables):
    lower = configurations(inner,128)
    upper = configurations(outer,128)
    patterns, counts = np.unique((lower.astype(np.uint64) << 25) | upper,return_counts=True)
    frequency = {}
    for n in (14,15):
        bits = (tables / f"side{n}.bin").read_bytes()
        assert len(bits) == 1 << 22
        hits = 0
        for code, count in zip(patterns,counts):
            code = int(code)
            required = code >> 25
            allowed = code & ((1 << 25) - 1)
            uncertain = allowed ^ required
            added = uncertain
            while True:
                mask = required | added
                if (bits[mask//8] >> (mask%8)) & 1:
                    hits += int(count)
                    break
                if added == 0:
                    break
                added = (added-1) & uncertain
        frequency[n] = hits
    return frequency


def main(tables):
    m = 128
    n = 5*m
    inner,outer = cell_bounds(m)
    frequency = possible_frequencies(inner,outer,tables)
    assert frequency == {14:15161,15:1292}
    sweep = np.logical_or.reduce([np.roll(outer,j*n//4,axis=0) for j in range(4)])
    assert int(sweep.sum()) == 284804
    print("Upper counts out of 16384 fundamental cells:",frequency)
    print("Upper count for the four horizontal translates:",int(sweep.sum()),"out of",n*n)
    q14,q15 = (Fraction(frequency[k],m*m) for k in (14,15))
    width = Fraction(9,32)
    full = width*(13+q14+q15)/25
    one_trimmed = width*(rho.high+(14+q15)/50)
    both_trimmed = width*Fraction(2,3)*(rho.high+(14+q15)/25)
    opposite = width*(rho.high+Fraction(int(sweep.sum()),4*n*n))
    for label,bound,stated in [
        ("One full signed polygon",full,"0.157548"),
        ("One cropped copy, other area at most rho",one_trimmed,"0.164721"),
        ("Both footprints cropped copies",both_trimmed,"0.162610"),
        ("Half-turn copies cropped independently",opposite,"0.134418")
    ]:
        assert bound < Fraction(stated)
        print(f"{label}: volume < {stated}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("tables",type=Path)
    main(parser.parse_args().tables)
