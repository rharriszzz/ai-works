"""Rebuild and exhaustively check the 7,924-square sign matrix.

Data and construction from Patrick Farrell, Hexagon 2612.10589v1, pp. 1–4
https://hexagonmath.org/pdf/2612.10589v1 (CC BY 4.0).
Independent implementation. Only NumPy and the standard library are needed.
Run directly for the full pair count. No matrix is written to disk.
"""
from hashlib import sha256
from math import comb
import numpy as np

WORDS = ('XYYyyYyYYyy', 'YZYYYyYyyzy', 'XYYyyyYyyyY', 'YYzYZyyYYyZ')
N = 7924
DIGEST = '554a101157ed2786971c38f15414431237813793ebc473178ee854cd55d237fa'


def sequences(values):
    """Expand the entry at zero and ten classes of nonzero indices mod 71."""
    positions = [0] * 71
    for j in range(70):
        positions[pow(7, j, 71)] = 1 + j % 10
    convert = dict(zip('XYZ', values))
    return np.array([[convert[w[i].upper()] * (1 if w[i].isupper() else -1)
                      for i in positions] for w in WORDS])


def large_block():
    """Goethals–Seidel array of signed letters with seven-by-seven tiles."""
    x = np.arange(71)
    a, b, c, d = sequences([1, 2, 3])[:, (x - x[:, None]) % 71]
    def rev(u):
        return u[:, -x]

    letters = np.block([
        [a, rev(b), rev(c), rev(d)],
        [-rev(b), a, -rev(d.T), rev(c.T)],
        [-rev(c), rev(d.T), a, -rev(b.T)],
        [-rev(d), -rev(c.T), rev(b.T), a],
    ])
    i = np.arange(7)
    tile = np.isin((i - i[:, None]) % 7, [1, 2, 4]).astype(np.int8)
    tiles = np.array([tile, 2 * tile - 1, np.ones_like(tile)])
    blocks = tiles[abs(letters)-1] * np.sign(letters).astype(np.int8)[:, :, None, None]
    p = blocks.transpose(0, 2, 1, 3).reshape(1988, 1988)
    order = [7 * ((group + 2 * tag) * 71 + ((-j if tag else j) % 71)) + point
             for group in range(2) for j in range(71)
             for point in range(7) for tag in range(2)]
    return p[np.ix_(order, order)]


def small_blocks():
    """Obtain the three order-1974 blocks with signed index shifts."""
    p, n = 1973, 1974
    x, y = 1, 0
    points = []
    for _ in range(n):
        points.append((x, y))
        x, y = (2*x + 2*y) % p, (x + 2*y) % p
    u, v = np.array(points, dtype=np.int32).T
    signs = np.full(p, -1, dtype=np.int8)
    signs[(np.arange(1, p)**2) % p] = 1
    signs[0] = 0
    c = signs[(u[:, None]*v - v[:, None]*u) % p]
    j = np.arange(n)

    def shifted(direction):
        out = np.zeros_like(c)
        for tag in range(2):
            for exponent in (0, 1, 2, 4):
                q, r = np.divmod(j + tag*(n//2) - direction*exponent*(2*n//7), n)
                out[r, j] = (1 if exponent else -1) * (1 - 2*(q % 2))
        return out

    idx = [(r + (2*n//7)*i + (n//2)*t) % n
           for r in range(n//14) for i in range(7) for t in range(2)]
    ix = np.ix_(idx, idx)
    return c[ix], shifted(1)[ix], shifted(-1)[ix]


def reconstruct():
    """Pair rows with complementary supports, then columns with equal labels."""
    a, w = 1974, 1988
    p = large_block()
    c, v, vp = small_blocks()
    h = np.zeros((N, N), dtype=np.int8)
    h[:w, :w], h[w:2*w, w:2*w] = p, -p.T
    i = np.arange(w)
    h[i, w+i] = h[w+i, i] = 1
    h[2*w:, 2*w:] = np.block([[c, v], [vp, -c]])

    def mix(rows, first, second):
        for i, j in zip(first, second, strict=True):
            total = rows[i] + rows[j]
            rows[j] = rows[i] - rows[j]
            rows[i] = total

    b = np.arange(a)
    e = np.arange(a, w)
    mix(h, b, 2*w+a+b)
    mix(h, w+b, 2*w+b)
    mix(h, e, w+(e ^ 1))
    mix(h.T, b, 2*w+b)
    mix(h.T, w+b, 2*w+a+b)
    mix(h.T, e, w+e)
    return h


def verify(h):
    if h.shape != (N, N) or h.dtype != np.int8 or not np.all(np.abs(h) == 1):
        raise ValueError('Expected a 7924 by 7924 array of signs')
    digest = sha256(h.tobytes()).hexdigest()
    print(f'{h.size:,} signs. Published byte digest matches: {digest == DIGEST}', flush=True)
    # Each opposite pair of entries contributes -1 and each equal pair +1.
    # int.bit_count counts differences exactly, including the final partial byte.
    rows = [int.from_bytes(r, 'big') for r in np.packbits(h > 0, axis=1)]
    count = 0
    for i, left in enumerate(rows):
        for j in range(i):
            if (left ^ rows[j]).bit_count() != N//2:
                raise ValueError(f'Nonorthogonal rows {j} and {i}')
            count += 1
    if count != comb(N, 2):
        raise ValueError('Incomplete comparison')
    print(f'{count:,} distinct pairs. Each differs in {N//2:,} positions.')
    if digest != DIGEST:
        raise ValueError('Valid matrix in a different encoding or order')


if __name__ == '__main__':
    verify(reconstruct())
