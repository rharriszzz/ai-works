"""Count ordered sums from Ari, Hexagon 2612.06197, by splitting into pairs."""
from array import array


def squares(limit):
    """Yield zero, then each positive binary word repeated twice, up to limit."""
    yield 0
    block = 1
    while (value := block * (1 + (1 << block.bit_length()))) <= limit:
        yield value
        block += 1


def ordered_counts(targets):
    """If p[s] counts ordered pairs with sum s, sum p[s] p[n-s] over s."""
    limit = max(targets)
    values = list(squares(limit))
    pairs = array('I', [0]) * (limit + 1)
    for a in values:
        for b in values:
            if a + b > limit:
                break
            pairs[a + b] += 1
    return [sum(count * pairs[n - s] for s, count in enumerate(pairs)
                if count and s <= n) for n in targets]


def exceptional(n):
    """At least three terms have the maximum width, counted separately."""
    if n == 0:
        return 1
    total = 0
    d = 2
    while 3 * (d // 2) * (d + 1) <= n:
        # Three terms repeat blocks with d/2 <= block < d. Count ordered
        # pairs of such blocks by intersecting an interval with its reflection.
        for other in squares(min(n, d * d - 1)):
            remaining, residue = divmod(n - other, d + 1)
            if residue:
                continue
            # A shorter term can be in any of the four positions.
            choices = 4 if other < d * (d + 1) // 2 else 1
            for x in range(d // 2, d):
                pair = remaining - x
                low = max(d // 2, pair - (d - 1))
                high = min(d - 1, pair - d // 2)
                total += choices * max(0, high - low + 1)
        d *= 2
    return total


if __name__ == '__main__':
    middle = 3 * 1024 * 1025
    targets = [middle - 1, middle, middle + 1]
    print('Target      Ordered sums    At least three widest    Other')
    for n, count in zip(targets, ordered_counts(targets)):
        same = exceptional(n)
        print(f'{n:,}   {count:>12,}    {same:>21,}    {count-same:>8,}')
