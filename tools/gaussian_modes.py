#!/usr/bin/env python3
"""Certify twenty modes of a single explicitly specified Gaussian mixture.

The five rational directions and the offset are David Tarkenton's
(https://hexagonmath.org/pdf/2701.01232v1#page=11). See the accompanying
note on why the exact tests below suffice. No numerical optimizer is trusted.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations
from math import exp, hypot
import json
from pathlib import Path

NORMALS = [(F(a, c), F(b, c)) for a, b, c in
           [(2015, 1632, 2593), (-135, 352, 377), (-1443, -76, 1445),
            (-380, -1419, 1469), (665, -432, 793)]]
D = F(25, 16)
S = 1000
SCALE = 10**55


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def means(s=S):
    return [(D*a-s*b, D*b+s*a) for a, b in NORMALS]


def newton(x, y, s):
    """Find candidates only. All final tests use exact rational arithmetic."""
    for _ in range(30):
        gx = gy = xx = xy = yy = 0.
        for u, v in NORMALS:
            a, b = float(u), float(v)
            r, t = a*x+b*y-float(D), (-b*x+a*y)/s-1
            e = exp(-(r*r+t*t)/2)
            h, k = a*r-b*t/s, b*r+a*t/s
            gx -= e*h
            gy -= e*k
            xx += e*(h*h-a*a-b*b/s**2)
            yy += e*(k*k-b*b-a*a/s**2)
            xy += e*(h*k-a*b*(1-1/s**2))
        det = xx*yy-xy*xy
        x, y = x-(yy*gx-xy*gy)/det, y-(xx*gy-xy*gx)/det
    return (F(f'{x:.12f}'), F(f'{y:.12f}'))


def centers(s=S):
    return [newton(float(a)*m, float(b)*m, s)
            for m in (-1.81, 1.92, 5.0) for a, b in NORMALS] + means(s)


def down(x):
    return F((x*SCALE).__floor__(), SCALE)


def neg_exp(t):
    """Enclose exp(-t) by alternating series, then eight outward-rounded squares."""
    require(t >= 0, 'Exponent has wrong sign')
    if t >= 160:
        return F(0), F(1, 2**160)
    term = total = F(1)
    for n in range(1, 33):
        term *= -t / (256*n)
        total += term
    lo, hi = down(total-term), -down(-total)
    for _ in range(8):
        lo, hi = down(lo*lo), -down(-hi*hi)
    return lo, hi


def derivatives(x, y, s=S):
    """Bounds on the two gradient entries and the three Hessian entries."""
    lo = [F(0)]*5
    hi = [F(0)]*5
    for a, b in NORMALS:
        r, t = a*x+b*y-D, (-b*x+a*y)/s-1
        h, k = a*r-b*t/s, b*r+a*t/s
        l, u = neg_exp((r*r+t*t)/2)
        factors = (-h, -k, h*h-a*a-b*b/s**2, h*k-a*b+a*b/s**2, k*k-b*b-a*a/s**2)
        for j, z in enumerate(factors):
            lo[j] += min(l*z, u*z)
            hi[j] += max(l*z, u*z)
    return list(zip(lo, hi))


def magnitude(pair):
    return max(map(abs, pair))


def certify(points, s=S):
    require(type(s) is int and s >= 1, 'Bad stretch')
    require(len(points)==20 and all(len(p)==2 and all(isinstance(z, F) for z in p)
                                    for p in points), 'Need twenty exact centers')
    require(all(a*a+b*b==1 for a, b in NORMALS), 'Normals must be unit vectors')
    radii = [F(1, 10**6)]*15 + [F(1, 1000*s*s)]*5
    for i, j in combinations(range(len(points)), 2):
        (x, y), (u, v) = points[i], points[j]
        require((x-u)**2+(y-v)**2 > (radii[i]+radii[j])**2, f'Overlap {i}, {j}')
    ratios = []
    for i, ((x, y), radius) in enumerate(zip(points, radii)):
        c = F(1, 1000) if i < 15 else F(1, 2*s*s)
        gx, gy, xx, xy, yy = derivatives(x, y, s)
        # At the center, H+(c+25r)I must be negative definite.
        a, b = xx[1]+c+25*radius, yy[1]+c+25*radius
        require(a<0 and b<0 and a*b>magnitude(xy)**2, f'Curvature at {i}')
        ratio = 2*(magnitude(gx)+magnitude(gy))/(radius*c)
        require(ratio < 1, f'Gradient at {i}')
        ratios.append(ratio)
    return ratios


def generate(points):
    require(points[15:] == means(), 'Far centers differ from the means')
    doc = {'stretch': S, 'offset': float(D), 'normals': [[float(a), float(b)] for a, b in NORMALS],
           'centers': [[float(a), float(b)] for a, b in points]}
    return 'const mixture = ' + json.dumps(doc, indent=2) + ';\n'


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    f = Path(__file__).resolve().parents[1] / 'calendar/modes/mixture.js'
    if args.write:
        pts = centers()
        certify(pts)
        f.write_text(generate(pts))
    data = json.loads(f.read_text().removeprefix('const mixture = ').removesuffix(';\n'),
                      parse_float=F, parse_int=F)
    pts = [tuple(p) for p in data['centers'][:15]] + means()
    require(generate(pts)==f.read_text(), 'Plot data do not match the specified mixture')
    ratios = certify(pts)
    print('20 disjoint discs, each containing a strict local maximum')
    print('Maximum ratios to gradient bound (must be below 1)')
    print('  Central 15:', format(float(max(ratios[:15])), '.6g'))
    print('  Distant 5:', format(float(max(ratios[15:])), '.6g'))
    print('Minimum distance:', min(hypot(float(x-u), float(y-v))
                                   for (x, y), (u, v) in combinations(pts, 2)))


if __name__ == '__main__':
    main()
