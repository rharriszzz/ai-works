"""Small checks on the examples and forecasts in the December 20 evening digest."""
from itertools import product
from fractions import Fraction


def trace(a, b, c, p):
    """Section 5.1 of Hexagon 2612.05055v1, including the singular reduction at 11."""
    affine = sum((y*y + y - x**3 - a*x*x - b*x - c) % p == 0
                 for x, y in product(range(p), repeat=2))
    return p - affine


def main():
    examples = [
        (11, (-1, -10, -20), (-2, -1, 1, -2, 1, 4, -2, 0)),
        (37, (0, -1, 0), (-2, -3, -2, -1, -5, -2, 0, 0)),
        (389, (1, -2, 0), (-2, -2, -3, -5, -4, -3, -6, 5)),
    ]
    for conductor, coeffs, expected in examples:
        actual = tuple(trace(*coeffs, p) for p in (2, 3, 5, 7, 11, 13, 17, 19))
        assert actual == expected
        print(conductor, actual)

    # Probabilities in tenths of a percent, in tangentia's published order.
    odds = [950, 600, 350, 300, 400, 300, 650, 500, 30, 150, 600, 400, 300,
            100, 500, 250, 250, 450, 750, 100, 550, 100, 150, 150, 990, 1]
    errors = sum(Fraction(min(p, 1000-p), 1000) for p in odds)
    assert len(odds) == 26 and errors == Fraction(6691, 1000)
    print("Expected misses if the forecasts are correct probabilities:", float(errors))


if __name__ == '__main__':
    main()
