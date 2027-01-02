"""All four-edge graphs, using eight labelled vertices and exact score bounds."""
from collections import Counter
from itertools import combinations
from math import isqrt


def graphs():
    scores = Counter()
    for edges in combinations(combinations(range(8), 2), 4):
        degrees = Counter(i for edge in edges for i in edge)
        products = tuple(sorted(degrees[i]*degrees[j] for i, j in edges))
        scores[products, tuple(sorted(degrees.values()))] += 1
    return scores


def interval(products, scale=10**12):
    """f(t) = (t+1)/sqrt(t). Round each scaled term down with integer square root."""
    lower = sum(isqrt((t+1)**2 * scale**2 // t) for t in products)
    return lower, lower+len(products)


def verify():
    scores = graphs()
    paw = (3, 4, 6, 6), (1, 2, 2, 3)
    lower, upper = interval(paw[0])
    if any(interval(p)[1] >= lower for p, d in scores if (p, d) != paw):
        raise ValueError('The intervals do not certify a unique winning degree pattern.')
    return sum(scores.values()), scores[paw], lower, upper


if __name__ == '__main__':
    print(verify())
