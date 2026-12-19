"""Check the finite steps on pp. 248–249 of https://hexagonmath.org/2612.03065v1.

This does not establish the estimates for the sieve weights.
"""

from fractions import Fraction
from math import isqrt


MARKS = (0, 2, 6, 12, 14, 20, 24, 30, 32, 42, 44, 54, 56, 62, 66, 72, 74,
         80, 84, 90, 96, 102, 104, 110, 116, 122, 126, 132, 140, 144, 146,
         150, 152, 156)
PRIMES = tuple(p for p in range(2, 35) if all(p % q for q in range(2, isqrt(p) + 1)))
OMITTED = (1, 1, 3, 1, 4, 8, 1, 3, 13, 18, 5)


def can_fit(width):
    """Can 34 positions in [0, width] omit a residue for every prime?

    For each prime choose one residue to forbid. Any admissible set survives
    some sequence of choices. Once a class is empty, all subsets still omit
    it. Primes above 34 impose no restriction on a final 34-element subset.
    """
    classes = [tuple(sum(1 << i for i in range(r, width + 1, p)) for r in range(p))
               for p in PRIMES]

    def search(bits, j):
        if bits.bit_count() < 34:
            return False
        if j == len(classes):
            return True
        if any(bits & mask == 0 for mask in classes[j]):
            return search(bits, j + 1)
        return any(search(bits & ~mask, j + 1) for mask in classes[j])

    return search((1 << (width + 1)) - 1, 0)


def main():
    if len(set(MARKS)) != 34 or max(MARKS) - min(MARKS) != 156:
        raise ValueError("Wrong size or width")
    for prime, residue in zip(PRIMES, OMITTED, strict=True):
        if not 0 <= residue < prime or any(m % prime == residue for m in MARKS):
            raise ValueError(f"Invalid omission {residue} modulo {prime}")
    # Translation preserves admissibility. The interval 0..155 therefore
    # covers every smaller possible span after subtracting the first mark.
    if can_fit(155) or not can_fit(156):
        raise ValueError("Unexpected result for the minimum span")
    print("34 distinct marks, all 11 omissions verified, minimum span 156")
    numerator = Fraction("0.9553671275858655")
    denominator = Fraction("0.95536081653125")
    margin = numerator - Fraction("1.000006605") * denominator
    if margin != Fraction("8.9642231109375e-10"):
        raise ValueError("Score calculation disagrees with Lemma 3.1115")
    print(f"Cross multiplication leaves {margin} > 0")


if __name__ == "__main__":
    main()
