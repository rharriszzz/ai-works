"""Thirteen Lennard-Jones atoms. A calculation along two paths, not a minimum proof.

Shell units fix the reference shell radius to one. Potential W(s) = a²/s⁶ − 2a/s³
uses squared distance s and a = R^(-6), with R in pair-minimum units.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import asin, cos, dist, fsum, pi, sin, sqrt


def exact():
    # S[j] is the sum of the j-th powers of 1/(2 ± 2/sqrt(5)).
    # The two numbers have sum 5/4 and product 5/16.
    S = [Q(2), Q(5, 4)]
    for _ in range(7):
        S.append(Q(5, 4)*S[-1] - Q(5, 16)*S[-2])

    def all_pairs(j):
        return 12 + 30*S[j] + 6*Q(1, 4)**j

    a = all_pairs(3)/all_pairs(6)
    ground = -a*all_pairs(3)

    # Relative angle u between rings changes by 2θ. Each cross pair has
    # squared distance s = (12 - 8 cos u)/5. There are 10 + 10 + 5 such pairs.
    def cross(j):
        return 10*S[j] + 5*Q(1, 4)**j

    def d2(j):
        # Sum the second derivatives of s^(-j) using
        # (s')² = -64/5 + 96s/5 - 4s² and s'' = 48/5 - 4s.
        return (j*(j+1)*(-64*cross(j+2)/5 + 96*cross(j+1)/5 - 4*cross(j))
                - j*(48*cross(j+1)/5 - 4*cross(j)))

    # Full squared displacement is 32 sin²(θ/2) ~ 8θ². For uniform
    # radial expansion by h it is 12h² and the excess is |E₀|((1+h)^(-6)-1)².
    twist = (a*a*d2(6) - 2*a*d2(3))/16
    return 1/a, ground, twist, -3*ground


R6, MINIMUM, TWIST, RADIAL = exact()


def points(delta=0, turn=True):
    """Use the same Euclidean displacement from the reference for both motions."""
    theta = 2*asin(delta/sqrt(32)) if turn else 0
    scale = 1 if turn else 1 + delta/sqrt(12)
    ring = 2*scale/sqrt(5)
    yield (0, 0, 0)
    for sign in (1, -1):
        yield (0, 0, sign*scale)
        for j in range(5):
            angle = 2*pi*j/5 + (0 if sign == 1 else pi/5) + sign*theta
            yield (ring*cos(angle), ring*sin(angle), sign*scale/sqrt(5))


def energy(coords):
    def pair(d):
        x = 1/(float(R6)*d**6)
        return x*(x-2)
    return fsum(pair(dist(p, q)) for p, q in combinations(coords, 2))


def check():
    assert R6 == Q(19443, 24256) and MINIMUM == -Q(287282, 6481)
    assert TWIST == Q(3145287269, 126010083)
    reference = list(points())
    assert abs(energy(reference) - float(MINIMUM)) < 1e-12
    for turn in (False, True):
        for d in (0.0001, 0.001, 0.01, 0.02, 0.028, 0.03):
            path = list(points(d, turn))
            assert abs(sum(dist(p, q)**2 for p, q in zip(reference, path)) - d*d) < 1e-14
            excess = energy(path) - float(MINIMUM)
            if turn:
                assert abs(excess-(energy(points(-d, turn))-float(MINIMUM))) < 1e-12
            else:
                formula = -float(MINIMUM)*((1+d/sqrt(12))**-6 - 1)**2
                assert abs(excess - formula) < 1e-12
            if d == 0.0001:
                assert abs(excess/d**2 - float(TWIST if turn else RADIAL)) < (1e-5 if turn else 0.03)


if __name__ == '__main__':
    check()
    print('R⁶, minimum, twist and radial coefficients:', R6, MINIMUM, TWIST, RADIAL)
    print('Radial / twist in the small displacement limit:', float(RADIAL/TWIST))
    for delta in (0.001, 0.01, 0.02, 0.028, 0.03):
        print(delta, *(energy(points(delta, turn)) - float(MINIMUM) for turn in (True, False)))
