"""Count stable marriages for one profile. This does not test the universal bound.

Preferences © T. Atashbar, 2026, https://hexagonmath.org/2612.00383v1
via Adam Taheri, https://hexagonmath.org/pdf/2612.11846v1#page=2
CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ (zero-based labels).
"""

from itertools import permutations

LEFT = ("031845276", "180327654", "275164803", "308154672", "462703185",
        "572648130", "645723081", "754618032", "813072564")
RIGHT = ("576481302", "645723081", "308164527", "754618032", "123057648",
         "418032675", "813275460", "031846257", "246750318")


def enumerate_stable(left=LEFT, right=RIGHT):
    """Yield assignments in left-hand order, keeping only mutually stable ones."""
    people = range(len(left))
    # Precompute the people each participant prefers to any given partner.
    better = [[tuple(map(int, order[:order.index(str(j))])) for j in people]
              for order in left]
    rank = [[order.index(str(i)) for i in people] for order in right]
    for partners in permutations(people):
        owner = [None] * len(left)
        for i, j in enumerate(partners):
            owner[j] = i
        if not any(rank[k][i] < rank[k][owner[k]]
                   for i, j in enumerate(partners) for k in better[i][j]):
            yield partners


if __name__ == "__main__":
    stable = list(enumerate_stable())
    pairs = {pair for partners in stable for pair in enumerate(partners)}
    print(f"{len(stable)} stable assignments, {len(pairs)} distinct pairs.")
