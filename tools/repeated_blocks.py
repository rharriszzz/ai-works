"""Finite check for the binary example in the December 22 report.

A block starts with 1. Repeat it three times to make a summand.
This calculation says nothing about integers beyond the chosen limit.
"""


def triples(limit):
    width = 1
    while True:
        base = 1 << width
        multiplier = base * base + base + 1
        if (base // 2) * multiplier > limit:
            return
        for block in range(base // 2, min(base, limit // multiplier + 1)):
            yield block * multiplier
        width += 1


def reachable(limit, steps):
    """Bit n of row k records a sum n using at most k summands."""
    mask = (1 << (limit + 1)) - 1
    values = list(triples(limit))
    rows = [1]  # Empty sum
    for _ in range(steps):
        old = new = rows[-1]
        for value in values:
            new |= (old << value) & mask
        rows.append(new)
    return rows


def decompose(target, rows):
    """Walk back through the rows, taking a summand when necessary."""
    if not (rows[-1] >> target) & 1:
        return None
    result = []
    for previous in reversed(rows[:-1]):
        if (previous >> target) & 1:
            continue
        term = next(v for v in triples(target) if (previous >> (target - v)) & 1)
        result.append(term)
        target -= term
    return result


if __name__ == '__main__':
    limit = 1_000_000
    rows = reachable(limit, 7)
    print('Positive binary triples through', limit, len(list(triples(limit))))
    for count, row in enumerate(rows[1:], 1):
        print(f'At most {count}: {row.bit_count() - 1:,} positive sums')
    seven = rows[7] & ~rows[6]
    print('Exactly seven needed:', seven.bit_count())
    for target in [(seven & -seven).bit_length() - 1, seven.bit_length() - 1]:
        terms = decompose(target, rows)
        print(target, '=', ' + '.join(map(str, terms)))
        print(' + '.join(format(t, 'b') for t in terms), '(binary)')
