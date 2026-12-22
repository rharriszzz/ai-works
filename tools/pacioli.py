"""Check two examples in Sussman, Hexagon 2612.05753v1, pp. 10–13.

This uses the paper's enclosure theorem. It checks finite arithmetic only.
"""
from fractions import Fraction
from math import isqrt


def coefficients(limit):
    # n = 1. Each odd-norm Gaussian integer has one primary associate
    # x+iy with x odd, y even and x+y = 1 modulo 4. Conjugates cancel
    # in the imaginary part, leaving the sum of their real coordinates.
    values = [0] * (limit + 1)
    radius = isqrt(limit)
    for x in range(-radius, radius + 1):
        if x % 2 == 0:
            continue
        for y in range(-radius, radius + 1):
            norm = x*x + y*y
            if norm <= limit and (x + y) % 4 == 1:
                values[norm] += x
    return values


def probe(k):
    m = 32 * (k + 7) // 12 + 1
    r = Fraction(m, m + 1)
    length = 0
    tail = 9 * m**2 / (1 - r)
    while tail >= Fraction(1, 2**k):
        length += 1
        tail *= r
    a = coefficients(length)
    value = sum(Fraction(a[j], j) * r**(3*j) for j in range(1, length + 1))
    return length, value, Fraction(2, 2**k)


if __name__ == '__main__':
    for stage in range(3):
        count, total, error = probe(stage)
        assert (abs(total) > error) == (stage == 2)
        print(f'Area 1, stage {stage}: {count} terms, {float(total):.12f} +/- {error}')
    assert count == 339 and total - error > Fraction(15548, 100000)
    u, v, w = Fraction(5, 2), Fraction(7, 2), Fraction(1, 2)
    assert v*v - u*u == u*u - w*w == 6
    assert (v-w, v+w, 2*u) == (3, 4, 5)
    print('Area 6: the squares 1/4, 25/4, 49/4 give the 3-4-5 triangle.')
