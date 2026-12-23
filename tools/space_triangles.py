"""Finite geometry check of https://hexagonmath.org/2612.06757v2, equations 2.1–2.2."""
from fractions import Fraction as F
from itertools import combinations, product
from math import acos, degrees, lcm, sqrt


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b*z-c*y, c*x-a*z, a*y-b*x


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def edges(t):
    return [sub(p, q) for p, q in combinations(t, 2)]


def separated(a, b):
    # Project both triangles onto each candidate axis. A strict gap suffices.
    # If intervals just touch, require a common vertex and a unique extreme
    # on at least one side. Then only that vertex can lie in both triangles.
    shared = len(set(a) & set(b))
    assert shared <= 1
    for u, v in combinations(edges(a)+edges(b), 2):
        normal = cross(u, v)
        if normal == (0, 0, 0):
            continue
        x, y = ([dot(normal, p) for p in t] for t in (a, b))
        for l, r in [(x, y), (y, x)]:
            hi, lo = max(l), min(r)
            if hi < lo or (shared and hi == lo and (l.count(hi) == 1 or r.count(lo) == 1)):
                return True
    return False


def check(m=11, M=100000):
    q = 4*(M+m)
    # Normalize each homogeneous point and clear
    # denominators after the section L=1. Omit the common sqrt(3) on y.
    Q = q**(4*m)
    def point(w, s, x, z):
        d = w*Q + x
        return F(s*Q, M*d), F(x, d), F(z, Q*d)
    triangles = [(point(0, 0, q**(2*k), q**(2*j)),
                  point(1, -M-j, 0, q**(2*j-1)), point(1, M+k, q**(2*k), 0))
                 for j, k in product(range(1, m+1), repeat=2) if 2*abs(j-k) < m]
    assert m % 2 and len(triangles) == ((3*m)**2+3)//12
    points = set().union(*triangles)
    assert len(points) == 3*m
    # Use a common integer scale along each axis for exact intersections.
    scales = [lcm(*(p[i].denominator for p in points)) for i in range(3)]
    coords = {p: tuple(int(x*s) for x, s in zip(p, scales)) for p in points}
    angles = []
    for t in triangles:
        for p, r, s in ((t[i], t[i-1], t[i-2]) for i in range(3)):
            u, v = sub(r, p), sub(s, p)
            assert cross(u, v) != (0, 0, 0)
            # Restore the omitted sqrt(3) through a factor of 3 in the metric.
            def inner(a, b):
                return dot(a, b)+2*a[1]*b[1]
            cosine_squared = inner(u, v)**2/(inner(u, u)*inner(v, v))
            assert inner(u, v) > 0 and F(249, 1000) < cosine_squared < F(251, 1000)
            angles.append(degrees(acos(sqrt(float(cosine_squared)))))
    count = 0
    for a, b in combinations([tuple(coords[p] for p in t) for t in triangles], 2):
        assert separated(a, b)
        count += 1
    return len(points), len(triangles), count, min(angles), max(angles)


if __name__ == '__main__':
    print('Points, triangles, pairs, approximate angle range', check())
