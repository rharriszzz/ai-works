"""Small calculations for the December 30 night report, using the standard library.

Run python3 tools/night_numbers.py. The inputs are transcribed from the
papers linked in reports/night-2026-12-30.md. These checks do not compute
Bernstein's constant, simulate a device or prove an extension theorem.
"""
from fractions import Fraction
from math import sqrt
from statistics import median

# Table 1 of Kwon and Choudhary, arXiv:2612.45395v1. Experiment, DFT in tesla.
ORBITS = {
    'MgB2': [(551, 658), (1534, 1688), (2705, 2728)],
    'LaB6': [(7894, 7840)],
    'PdCoO2': [(29300, 29008), (30700, 28668)],
    'PdTe2': [(2350, 2472), (2675, 2761), (3534, 2965), (5324, 5304)],
    'PtTe2': [(1703, 1546), (1971, None), (6068, 3524)],
    'LaSb': [(212, 265)],
    'CoSi': [(566, None), (668, None)],
}


def errors():
    pairs = [pair for material in ORBITS.values() for pair in material]
    return ([100*abs(x-y)/x for x, y in pairs if y is not None],
            [x for x, y in pairs if y is None])


def quartic():
    """Find the equal-error quartic on [0, 1] for |x|, by symmetry.

    Subtract an even quartic from x. The error has the same value at 0
    and at its interior minimum v. Together with stationarity at v this
    fixes both nonconstant coefficients. After rescaling x = v*t the
    derivative 1 - 3t + 2t^3 has its other positive zero at r. Match
    the maxima at r*v and 1. The difference decreases strictly on (0, 1).
    """
    r = (sqrt(3)-1)/2
    peak = r - 1.5*r**2 + 0.5*r**4
    lo, hi = 0.5, 1
    for _ in range(55):
        v = (lo+hi)/2
        if 1 - 1.5/v + 0.5/v**3 > peak*v:
            lo = v
        else:
            hi = v
    return -0.5/v**3, 1.5/v, peak*v/2, (0, r*v, v, 1)


def null_ratio(p):
    # Hexagon 2612.12810v1, abstract, h = 2 and B(z, 2) = 1/(z*(z+1)).
    b = (1+p)/(1-p)
    return 3*b/(2*b+1)


def split():
    # Rahmani et al., arXiv:2612.45523v1, p. 6. Use the real wavelengths in nm.
    hc = 1239.841984  # eV nm
    return 1e6*hc*(1/531.839344 - 1/531.869372)


if __name__ == '__main__':
    a, b, c, points = quartic()
    print('Quartic coefficients (x^4, x^2, 1)', a, b, c)
    print('Errors at the four contacts on [0, 1]',
          [x - (a*x**4+b*x**2+c) for x in points])
    print('B1, B2 and first extrapolation', 0.25, 4*c, 4*c+(4*c-0.25)/3)
    matched, missing = errors()
    print('Matched compound orbits', len(matched), 'median %', median(matched),
          'maximum %', max(matched), 'unmatched (T)', missing)
    print('Mode spacing (microelectronvolts)', split(), 'in lower linewidths', split()/19.63)
    for p in [Fraction(1, 2), Fraction(2, 3)]:
        print('Scale exponent', p, 'null limit', null_ratio(p))
