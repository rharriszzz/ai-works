"""Check the four-digit example in https://hexagonmath.org/2612.06750v1."""
from decimal import Decimal


def decimal_digits(places=102127):
    # Sum 1/k! through n, maintaining an integer numerator over n!.
    num = den = 1
    n = 0
    scale = 10**places
    while den < 10*scale:
        n += 1
        num = num*n + 1
        den *= n
    # The remaining tail times n! is bounded by sum((n+1)^-k, k>=1) = 1/n.
    lower = num*scale // den
    assert lower == (n*num + 1)*scale // (n*den)
    return str(Decimal(lower))[1:]


def first_endings(digits, width):
    ends = {}
    for i in range(width, len(digits)+1):
        ends.setdefault(digits[i-width:i], i)
    return ends


if __name__ == '__main__':
    digits = decimal_digits()
    for width in range(1, 5):
        ends = first_endings(digits, width)
        assert len(ends) == 10**width
        print(width, 'digits, last block and ending position', list(ends.items())[-1])
