"""Exhaustive deterministic decision-tree depths for the Buss & Buss question.

See https://hexagonmath.org/2612.11513v1. A state is an interval of graphs
between the edges already known to exist and those still possible.
"""
from functools import cache
from itertools import combinations


def all_thresholds(n):
    edges = list(combinations(range(n), 2))
    full = (1 << len(edges)) - 1
    incident = [sum(1 << i for i, e in enumerate(edges) if v in e) for v in range(n)]
    for d in range(1, n):
        scores = [sum((g & row).bit_count() >= d for row in incident)
                  for g in range(full + 1)]
        for k in range(1, n + 1):
            @cache
            def depth(low, high):
                if scores[low] >= k or scores[high] < k:
                    return 0
                available = low ^ high
                best = available.bit_count()
                while available:
                    bit = available & -available
                    available -= bit
                    # The questioner chooses a pair. The answering side can
                    # force the more expensive of its two possible answers.
                    best = min(best, 1 + max(depth(low | bit, high), depth(low, high ^ bit)))
                return best
            yield (k, d), depth(0, full)
            depth.cache_clear()


if __name__ == '__main__':
    for n in range(2, 6):
        results = dict(all_thresholds(n))
        print(n, 'people,', len(results), 'threshold pairs, depths', set(results.values()))
