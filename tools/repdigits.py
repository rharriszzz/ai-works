"""Small exact cases of OEIS A336748, independent of the proposed formula.

Bit m in layer k means that m is a sum of at most k positive decimal
repdigits, with repetition. All addends are positive, so truncating to
0..limit cannot discard an intermediate sum needed in that interval.
"""


def repdigits(limit):
    unit = 1
    while unit <= limit:
        for digit in range(1, 10):
            if digit * unit > limit:
                break
            yield digit * unit
        unit = 10 * unit + 1


def thresholds(limit):
    """Yield (minimum number of terms, first such integer, example terms)."""
    if limit < 0:
        raise ValueError("The bound must be nonnegative")
    terms = list(repdigits(limit))
    mask = (1 << (limit + 1)) - 1
    layers = [1]  # Only zero has an empty representation.
    while layers[-1] != mask:
        prev = layers[-1]
        # The lowest zero bit marks the first integer still missing.
        first = (prev ^ (prev + 1)).bit_length() - 1
        # Since 1 is available, first is covered in the very next layer.
        left = first
        witness = []
        for layer in reversed(layers):
            t = next(t for t in reversed(terms)
                     if t <= left and (layer >> (left - t)) & 1)
            left -= t
            witness.append(t)
        yield len(layers), first, witness
        current = prev
        for t in terms:
            current |= prev << t
        layers.append(current & mask)


if __name__ == '__main__':
    for k, first, parts in thresholds(34_000_000):
        print(k, first, '=', ' + '.join(map(str, parts)))
