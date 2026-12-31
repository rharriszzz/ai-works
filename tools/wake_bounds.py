"""Check the rounding on p. 57 of Padhi, Hexagon 2612.13011v1, using exact arithmetic.

Pass data/re50/final/explicit_part.tar.xz and scripts/a909/beta916.npz
from prod/final_proof at 7133f34addb4ccad225891c550afb4a70cabc25e.
The input Gram and error tables are assumed, not re-integrated.
No external packages or execution of downloaded code needed.
"""
import argparse
import ast
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
import math
from pathlib import Path
import re
from struct import iter_unpack
import tarfile
import zipfile


PARTS = '1dffcdb3676d7220edc47814537d1c2ed6bdd93c0062b72e89290a22ba49ceb3'
WEIGHTS = '4483a9955bbb6c984339a484f8bbc793ecb0f8157a2863aa81e1d3da55ff4f5c'
PRINTED = ['1.319', '0.856', '0.782', '0.0015']
LOWER = ['1.31921895', '0.85603934', '0.78240092', '0.00152699']
CEILINGS = ['1.319220', '0.856047', '0.782402', '0.001528']


def require(value, message):
    if not value:
        raise ValueError(message)


def vector(archive, name, shape):
    """Read only C-order v1 arrays of binary64, preserving every bit."""
    data = archive.read(name+'.npy')
    require(data[:8] == b'\x93NUMPY\x01\x00', 'unknown header')
    start = 10+int.from_bytes(data[8:10], 'little')
    header = ast.literal_eval(data[10:start].decode('ascii'))
    require(header == dict(descr='<f8', fortran_order=False, shape=shape)
            and len(data)-start == 8*math.prod(shape), 'unexpected array')
    return [Q(x) for x, in iter_unpack('<d', data[start:])]


def matrices(parts, weights):
    for path, digest in ((parts, PARTS), (weights, WEIGHTS)):
        require(sha256(path.read_bytes()).hexdigest() == digest, 'unexpected version of '+str(path))
    with zipfile.ZipFile(weights) as z:
        beta = vector(z, 'beta', (35,))
    require(min(beta) > 0, 'weight must be positive')
    sums = [Q(0)]*(4*35*35)
    errors = [Q(0)]*4
    radii = []
    with tarfile.open(parts, 'r|xz') as src:
        for member in src:
            if not member.isfile() or not re.fullmatch(r'M_[0-9]+\.npz', Path(member.name).name):
                continue
            with zipfile.ZipFile(BytesIO(src.extractfile(member).read())) as z:
                radii.append(vector(z, 'r', (2,)))
                sums = [a+b for a, b in zip(sums, vector(z, 'G', (4, 35, 35)))]
                errors = [a+b for a, b in zip(errors, vector(z, 'E2', (4,)))]
    radii.sort()
    require(len(radii) == 11 and radii[0][0] == 1 and radii[-1][1] > 10147
            and all(a < b for a, b in radii)
            and all(a[1] == b[0] for a, b in zip(radii, radii[1:])), 'radial ranges')
    for k in range(4):
        # modes17.py uses the lower triangle for both halves.
        matrix = [[sums[(k*35+i)*35+j]*beta[i]*beta[j] for j in range(i+1)] for i in range(35)]
        yield matrix, beta, max(beta)*errors[k]


def below(matrix, beta, bound):
    """Is the largest eigenvalue of sqrt(B) G sqrt(B) below bound squared?

    Congruence gives bound^2 B - B G B. Clear denominators and check positive
    definiteness by the signs of the leading minors (Bareiss elimination).
    A zero pivot would be inconclusive for the requested strict lower bound.
    """
    a = [[-x if j < i else bound*bound*beta[i]-x for j, x in enumerate(row)]
         for i, row in enumerate(matrix)]
    scale = math.lcm(*(x.denominator for row in a for x in row))
    a = [[x.numerator*(scale//x.denominator) for x in row] for row in a]
    prev = 1
    for k, row in enumerate(a):
        pivot = row[k]
        require(pivot != 0, 'vanishing minor')
        if pivot < 0:
            return False
        for i in range(k+1, len(a)):
            for j in range(k+1, i+1):
                value = pivot*a[i][j]-a[i][k]*a[j][k]
                a[i][j], rem = divmod(value, prev)
                require(not rem, 'inexact determinant step')
        prev = pivot
    return True


def check(parts, weights):
    for k, (matrix, beta, err2) in enumerate(matrices(parts, weights)):
        lo = Q(LOWER[k])
        hi = lo + Q(1, 10**8)
        require(lo > Q(PRINTED[k]) and not below(matrix, beta, lo)
                and below(matrix, beta, hi), 'bracket failed')
        delta = Q(CEILINGS[k])-hi
        require(delta > 0 and 0 <= err2 < delta*delta, 'insufficient rounding margin')
        print(f'N{k} before jump correction: stored matrix root in '
              f'({LOWER[k]}, {float(hi):.8f}), with error below {CEILINGS[k]}.')


def sensitivity():
    """Test sufficient margins for the four jump corrections, conditionally."""
    margins = list(map(Q, ['0.00029', '0.003', '0.00125', '0.010']))
    # p. 57 bounds the unweighted x and weighted y derivatives of j.
    # For the radial derivative use |y|/r <= 0.2 on the strip, and allow
    # 1e-6 separately for the thin ring. On r > 400, epsilon = 4.25.
    dx, dy, axis = map(Q, ['0.0007', '0.0025', '0.00078'])
    require(Q('4.25')*dx**2+dy**2 < margins[1]**2, 'weighted gradient')
    require(dx+Q('0.2')*Q('3.163')*axis+Q('0.000001') < margins[2]
            and Q('3.163')**2 > 10, 'radial gradient')
    require(Q(10148, 400)**2 < Q('3.7')**5
            and Q('3.7')**2*(dx**2+dy**2/Q('4.25')) < margins[3]**2,
            'outer gradient')
    n0, n1, n2, n3 = [Q(n)+d for n, d in zip(CEILINGS, margins)]
    # Lemma 14.2. Round radicals up, compare squared quantities throughout.
    r, s, t = map(Q, ['8.306624', '4.472136', '5.059645'])
    require(r*r > 69 and s*s > 20 and t*t > Q('25.6'), 'radical bound')
    e2 = n0*n0/Q('0.012')
    c2 = Q('1.49')*e2 + 5*((n1+r*n2)**2 + (s+t)**2*n3*n3)
    scale = Q('0.997')
    require(e2/scale < Q('12.064')**2 and c2/scale**3 < Q('22.185')**2
            and margins[0]**2/scale**3 < Q('0.0003')**2, 'final margins')
    return e2/scale, c2/scale**3


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('parts', type=Path)
    parser.add_argument('weights', type=Path)
    args = parser.parse_args()
    check(args.parts, args.weights)
    sensitivity()
    print('With the stated allowances for jumps: E < 12.064 and C_e < 22.185.')
