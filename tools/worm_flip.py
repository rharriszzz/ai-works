"""Exact orientation test for one particular unit zigzag in Choi's nonagon.

Run with python3 tools/worm_flip.py. Only integer arithmetic is used.
The all-curves statements in the two papers are separate from this check.
"""
from itertools import combinations
import json
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / 'calendar/worm/index.html'
SIDES = json.loads(PAGE.read_text().split('const raw=')[1].split(';')[0])
POINTS = [(0, 0), (5, 12), (49, 12), (54, 24)]
SCALE = 70  # lengths 13 + 44 + 13


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def weights():
    """Nonnegative combinations of three normals that cancel a translation."""
    for i, j, k in combinations(range(len(SIDES)), 3):
        a, b, c = SIDES[i], SIDES[j], SIDES[k]
        x, y, z = det(b, c), det(c, a), det(a, b)
        if min(x, y, z) > 0:
            yield i, j, k, x, y, z


def turned(c, s, quarter):
    for _ in range(quarter):
        c, s = -s, c
    return [(c*x - s*y, s*x + c*y) for x, y in POINTS]


def exclude_all(bins=512):
    """Each bin covers an interval of t = tan(angle / 2) in one quadrant.

    The angular distance from the bin midpoint is at most 1/bins, since
    the derivative of 2 atan(t) is at most 2. Every point is within distance
    one of the origin. Thus a fit somewhere in the bin implies a midpoint
    fit after relaxing each ax+by <= h by (|a|+|b|)/bins.
    """
    triples = list(weights())
    excluded = 0
    for quarter in range(4):
        for index in range(bins):
            p, q = 2*index + 1, 2*bins
            points = turned(q*q - p*p, 2*p*q, quarter)
            denom = SCALE * (q*q + p*p)
            # Each entry bounds a*shift_x + b*shift_y, scaled by denom*bins.
            upper = [(h*denom - max(a*x + b*y for x, y in points))*bins
                     + (abs(a) + abs(b))*denom for a, b, h in SIDES]
            if not any(x*upper[i] + y*upper[j] + z*upper[k] < 0
                       for i, j, k, x, y, z in triples):
                raise ValueError(f'Unresolved orientation {quarter}, {index}')
            excluded += 1
    return excluded


def reflected_fit():
    # Flip vertically, rotate with cos=99/101 and sin=20/101, then translate.
    denom = SCALE * 101 * 1000
    points = [((99*x + 20*y)*1000 + 402*SCALE*101,
               (20*x - 99*y)*1000 + 196*SCALE*101) for x, y in POINTS]
    return all(a*x + b*y < h*denom for a, b, h in SIDES for x, y in points)


if __name__ == '__main__':
    print('Unflipped intervals excluded:', exclude_all())
    if not reflected_fit():
        raise ValueError('The reflected placement failed')
    print('Reflected placement strictly inside all nine sides.')
