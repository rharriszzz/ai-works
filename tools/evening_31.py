"""Finite checks for December 31. These calculations do not prove the preprints."""
from fractions import Fraction
from itertools import product
from math import fsum, log10, pi, tan


def patterns(n):
    """Rectangle meetings compatible with the weight and angle totals for three pieces.

    Assume the angle balance lemmas used by Moore. A boundary triple has weight 2.
    Every interior meeting has three pieces and hence weight 1. On the rectangle
    a side, a convex interior or a straight interior contributes 1, 2 or 1 to Xi.
    """
    if n < 9:
        raise ValueError('the saturation argument requires at least nine vertices')
    for sides, corners, triples, convex, straight, reflex in product(range(5), repeat=6):
        boundary = sides + corners
        if boundary < 2 or triples > boundary:
            continue
        if boundary + triples + convex + straight + reflex != 4:
            continue
        rect = sides + 2*convex + straight
        source = rect - (n-4)
        if source < 0:
            continue
        # A reflex record can supply one alpha only with a larger complementary
        # angle. For Xi >= 5 there cannot even be a reflex meeting.
        assert not triples and not reflex
        assert 0 <= source <= 1
        yield (sides, corners, convex, straight), source


def pairings(angles, targets):
    """All pairings of labelled slots, testing the multiset of pair sums once."""
    if not angles:
        return int(not targets)
    count = 0
    for i in range(1, len(angles)):
        total = angles[0] + angles[i]
        if total in targets:
            other = list(targets)
            other.remove(total)
            count += pairings(angles[1:i]+angles[i+1:], other)
    return count


def obstruction(n):
    alpha = 180-Fraction(360, n)
    for pattern, extra in patterns(n):
        sides, corners, convex, straight = pattern
        angles = [90]*(4-corners) + [180-alpha]*(sides+straight) + [360-2*alpha]*convex
        targets = [alpha]*(4-extra) + [180]*extra
        if not corners:
            tests = [angles]
        else:
            # A split corner supplies y,90-y. They cannot be paired together.
            # Each possible y therefore comes from matching it with a fixed angle.
            assert corners == 1
            options = {t-a for t in targets for a in angles if 0 < t-a < 90}
            tests = [angles+[y, 90-y] for y in sorted(options)]
        assert all(len(test) == len(targets)*2 for test in tests)
        yield pattern, sum(pairings(test, targets) for test in tests)


def cauchy(n=256):
    """One site, energy 1, absorption 1/2, Cauchy width 1/2. Midpoint rule."""
    values = [1/(0.5*tan(pi*((j+.5)/n-.5))-1-.5j) for j in range(n)]
    mean = complex(fsum(y.real for y in values), fsum(y.imag for y in values))/n
    power = fsum(abs(y)**2 for y in values)/n
    return mean, power


def eigen_pair(a, b):
    """Conjugate cubes for a+b√(-3) with its partner a-b√(-3)."""
    real, imaginary = a**3-9*a*b*b, 3*a*a*b-3*b**3
    return real, imaginary, (1, -2*real, real*real+3*imaginary**2)


def hecke(p):
    """Enumerate every generator of norm p congruent to 1 modulo omega-1.

    Write a+b*omega, omega^2+omega+1=0. In 1,√(-3) coordinates
    the coefficients are a-b/2,b/2. Completing the square bounds |a|,|b|.
    """
    from math import isqrt
    r = isqrt(4*p//3)
    return {eigen_pair(a-Fraction(b,2), Fraction(b,2))
            for a,b in product(range(-r,r+1), repeat=2)
            if a*a-a*b+b*b == p and (a+b)%3 == 1}


def extra_digits():
    # Proper time per segment scales by 2**(p-1) as the distance to 1 halves.
    return (100_000_000-1)*log10(2)


if __name__ == '__main__':
    for n in (9, 10, 11):
        print(n, list(obstruction(n)))
    for n in (8, 16, 32, 64, 128, 256):
        print(n, cauchy(n))
    for p in (2, 7, 13):
        print(p, [tuple(map(int, x[2])) for x in hecke(p)])
    print('Proper time gain in orders of magnitude', extra_digits())
