"""Recheck two sets of sign constructions using only Python integer arithmetic.

Sequence and table data transcribed from the CC BY 4.0 papers
Artem Germanov, https://hexagonmath.org/pdf/2612.04083v1 (section 4),
Austin Schumer, https://hexagonmath.org/pdf/2612.04079v1 (tables 1 and 2).
No search code or precomputed matrix files needed.
"""

from hashlib import sha256
from math import comb

PAIRS = [
    (
        "+--++-++----+--+-+---+-++++-++++-++-++++++--+-+++-++--+---++-----+"
        "++-++++-+-+-+-+----++--++---++++--+-+---",
        "+-+--+-+++---++++++++--+-+-+--+++-+++-+++-++++--+-+-++++------+-++"
        "++++-++-+--+--++-++-++---+++---++-+----+",
    ),
    (
        "-++++++-+----++++-+---++---++---+-----+++-++-+---+---+---++--+--++"
        "++-++-+-+---+-++---+-++--++-+-+++-+-++--+++-+-++++-+--+-+--++-++",
        "--++++-+++----++++--+--+---+-+-++---++--++-+++++++++-++-+---+---+-"
        "+-++-++-+-++-+---+++++-----++---+-+++++--+----+++++-+-++++-+++++",
    ),
    (
        "-+-+-+-+-++-+++++-+---+-+---+++---+-++--+-+-++++++--+++-++++-++--+"
        "++++----+-+-++-++-+++--++++-+--+-++------------+-++++-+---+++--+",
        "--+++++-++-++--+-++-++++--+-++-+++-------++++++-+++--++---+++-+++-"
        "--++++-+--++-++-+-+++--+--+---+-++---++-+---++-+++-++---+--+-+++",
    ),
]

# Table 1, columns e, o, A, C, delta.
ARRAY = """
100032332211 300021223113 ++++++++++++ +---+-++-+-- -+++-+--+-++
010023213132 030021231312 +-+-++-+---+ +++---+-+++- -+--+-++-+--
001032312123 003012132321 +--+-+++-+-- +-++-++----- --+-+-++-+--
000131132223 000333221112 ++--+++-+--- ++-+-+-+-++- ---++-++-+--
311220003132 322110003231 ++-+---++--+ +-++---+++-+ ++++++---+--
133302001221 322201001133 ++++-+----+- +++++-++--++ ----+++++-++
133200201312 233100102321 +-+++---++-- ++-++---+--- ++++-++--+--
232300021311 112200013233 +++---+--+-+ +-+-++-++-+- ----+-+-+-++
311223213000 211332312000 +--++-+---++ +---------++ +++++-++--++
223311120300 121233310200 +-+---+++-+- +++-++---+-+ -----+------
322113120030 233112130020 +----+--++++ +--++++-++++ +++++-+++--+
222111330003 111323320002 ++--+--+-++- ++---++++--+ -----+---+-+
""".strip().splitlines()

# Table 2, sets S, T and corresponding page 6 file digests.
INPUTS = [
    (
        {2, 3, 7, 8, 17, 18, 19, 21, 22, 23, 24, 26, 27, 28, 30, 32, 34, 37},
        {1, 3, 7, 11, 12, 13, 14, 15, 16, 17, 21, 23, 24, 28, 29, 31, 32, 35,
         38, 40, 46, 47, 48, 49, 51, 52, 54, 56, 57, 65, 66, 67, 73, 74, 75, 76,
         77, 78, 79, 80, 81, 83, 84, 87, 90, 91, 92, 94, 96, 97, 98, 102, 107, 110,
         111},
        "c60747ea224ed8f93bc84d78fe1e7b876a9b7beb142723feefd29e6fc20fe5a9",
    ),
    (
        {0, 2, 4, 5, 12, 13, 17, 18, 20, 21, 24, 26, 28, 29, 31, 32, 34, 36},
        {2, 3, 6, 7, 8, 10, 11, 14, 15, 19, 21, 22, 24, 26, 27, 29, 31, 32,
         34, 35, 36, 37, 40, 44, 46, 47, 50, 51, 52, 55, 56, 60, 62, 64, 66, 70,
         71, 72, 73, 74, 75, 76, 79, 82, 83, 85, 87, 88, 91, 100, 105, 106, 107, 109,
         111},
        "d33b0331bb06f3e40d7ad4f49f9418fe9be8c2e0e9f26dcb85c459ab14ae4e6f",
    ),
]


def verify_pairs():
    checks = 0
    for a, b in PAIRS:
        size = len(a)
        if size != len(b) or set(a + b) != {"+", "-"}:
            raise ValueError("Invalid sign rows")
        for shift in range(1, size):
            matches = sum(sign == row[(i + shift) % size]
                          for row in (a, b) for i, sign in enumerate(row))
            if matches != size:
                raise ValueError(f"Nonzero total at shift {shift}")
            checks += 1
        sums = []
        for row in (a, b):
            signs = [1 if c == "+" else -1 for c in row]
            sums.extend([abs(sum(signs)), abs(sum(signs[::2]) - sum(signs[1::2]))])
        print(f"Length {size}, absolute ordinary and alternating sums {sorted(sums)}")
    print(f"All {checks} nonzero shifts cancel.")


def blocks(s, t):
    """Build the four functions from equation (7), then each block's first row."""
    p = 571
    a, b = [1] * p, [1] * p
    for exponent in range(p - 1):
        pos = pow(3, exponent, p)
        if exponent % 38 in s:
            a[pos] = -1
        if exponent % 114 in t:
            b[pos] = -1
    functions = [a] + [[b[d * i % p] for i in range(p)] for d in (1, 109, 109**2)]
    for line in ARRAY:
        parts = []
        for e, o, sign_a, sign_c, direction in zip(*line.split(), strict=True):
            even, odd = functions[int(e)], functions[int(o)]
            u, v, delta = (1 if c == "+" else -1 for c in (sign_a, sign_c, direction))
            values = [u * (even[z] + even[-z]) + v * (odd[z] - odd[-z])
                      for z in (delta * y for y in range(p))]
            if set(values) - {-2, 2}:
                raise ValueError("Expected only signed units after dividing by two")
            parts.append((delta, bytes(43 if x == 2 else 45 for x in values)))
        yield parts


def verify_matrix(s, t, expected):
    digest = sha256()
    rows = []
    table = bytes.maketrans(b"+-", b"10")
    for parts in blocks(s, t):
        # g(delta*y - x) shifts the first row right by delta*x places.
        for x in range(571):
            row = b"".join(b[-d*x:] + b[:-d*x] for d, b in parts)
            if len(row) != 6852:
                raise ValueError("Bad row length")
            digest.update(row + b"\n")
            rows.append(int(row.translate(table), 2))
    if len(rows) != 6852 or digest.hexdigest() != expected:
        raise ValueError("Matrix differs from the one reported on page 6")
    for i, a in enumerate(rows):
        for j in range(i):
            # Dot product zero iff exactly half of the signs differ.
            if (a ^ rows[j]).bit_count() != 3426:
                raise ValueError(f"Rows {j} and {i} are not orthogonal")
    print(f"{expected[:12]} matches. All {comb(len(rows), 2):,} row pairs orthogonal.")


if __name__ == "__main__":
    verify_pairs()
    for entry in INPUTS:
        verify_matrix(*entry)
