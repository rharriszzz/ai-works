"""Exhaust Wicoff's 36-bead example (https://hexagonmath.org/2612.12615v1,
Figure 1, CC BY 4.0). Each half lists values in physical left-to-right order.
The three recipients are labelled, so renaming them gives a different split.
"""
from collections import Counter
from itertools import groupby

RED = (50,) * 6 + (0, 0, 0, 12, 0, 0, 0, 1, 8, 0, 1, 50)
BLUE = (1, 0, 0, 8, 1, 0, 0, 0, 12, 0, 0, 0) + (50,) * 6
EXAMPLE = "XXX" + "Y"*6 + "XX" + "Z"*6 + "X"*7 + "Z" + "Y"*6 + "Z"*5


def halves(max_runs, word="", left=(6, 6, 6)):
    """Form maximal constant runs. Each remaining owner needs at least one."""
    if not any(left):
        yield word
        return
    if sum(q > 0 for q in left) > max_runs:
        return
    for i, owner in enumerate("XYZ"):
        if word.endswith(owner):
            continue
        for length in range(1, left[i]+1):
            rest = left[:i] + (left[i]-length,) + left[i+1:]
            yield from halves(max_runs-1, word + owner*length, rest)


def values(word, beads):
    bundles = [[v for who, v in zip(word, beads, strict=True) if who == owner]
               for owner in "XYZ"]
    return tuple(map(sum, bundles)), tuple(map(max, bundles))


def count():
    # At most seven cuts overall. The other half needs at least two,
    # so each half has at most five internal cuts (six runs).
    red, blue = [], []
    for word in halves(6):
        cuts = sum(1 for _ in groupby(word)) - 1
        red.append((cuts, word[-1], *values(word, RED)))
        blue.append((cuts, word[0], *values(word, BLUE)))
    blue.sort()
    fair, ef1 = Counter(), Counter()
    best = {}
    for rc, last, rv, rm in red:
        for bc, first, bv, bm in blue:
            if rc + bc > 7:
                break
            cuts = rc + bc + (last != first)
            if cuts > 7:
                continue
            totals = [x+y for x, y in zip(rv, bv)]
            residual = max(t-max(a,b) for t, a, b in zip(totals, rm, bm))
            gap = residual - min(totals)
            fair[cuts] += 1
            if gap <= 0:
                ef1[cuts] += 1
            best[cuts] = min(best.get(cuts, gap), gap)
    return [(c, fair[c], ef1[c], best[c]) for c in sorted(fair)]


if __name__ == "__main__":
    print("cuts | equal counts | also EF1 | smallest gap")
    for row in count():
        print(*row, sep=" | ")
    print("Figure 1 totals and largest beads", values(EXAMPLE, RED + BLUE))
