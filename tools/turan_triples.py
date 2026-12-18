"""Independent finite checks of Ma and Zhao, arXiv:2612.29241v1, sections 2–3.

Run with python3 tools/turan_triples.py. Use rational probabilities throughout.
Enumerate unordered class multisets for local obstructions, but ordered class
assignments for probabilities. Distinct vertices may have the same class.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

EPS = F(1, 100_000_000)
HALF = F(1, 2)
X = ('X1', 'X2', 'X3')
Y = (('Y1',), ('U2', 'V2'), ('U3', 'V3'))
Z = (('P', 'Q', 'S'), ('Z2',), ('Z3',))
C = {'X1', 'Y1', 'P'}
W = dict.fromkeys(X, 3 * EPS)
W.update(Y1=HALF - 79 * EPS, P=76 * EPS, Q=152 * EPS, S=HALF - 316 * EPS)
for j in ('2', '3'):
    W['U' + j], W['V' + j], W['Z' + j] = 15 * EPS, 29 * EPS, 35 * EPS
W6 = {u: w * F(2, 5) for u, w in W.items()}
W6.update(dict.fromkeys('BDE', F(1, 5)))


def colours():
    """Probabilities of red for unordered pairs inside the original 13 classes."""
    table = {}

    def set_pairs(left, right, probability=F(1)):
        for u, v in product(left, right):
            table[u, v] = table[v, u] = probability

    set_pairs(X, X)
    for u in ('Y1', 'Q', 'S'):
        set_pairs([u], [u])
    for i, x in enumerate(X):
        set_pairs([x], Y[i])
        set_pairs(set(X) - {x}, Z[i])
    set_pairs(Z[0], Y[1] + Z[1] + Y[2] + Z[2])
    set_pairs(Y[1], Z[2])
    set_pairs(Y[2], Z[1])
    set_pairs(['P'], ['Q', 'S'])
    for j in ('2', '3'):
        set_pairs(['V' + j], ['U' + j, 'Z' + j])
        set_pairs(['U' + j], ['Z' + j], F(3, 5))
    set_pairs(['Y1'], ['Q'], HALF)
    set_pairs(['Q'], ['S'], HALF - 389 * EPS / (1 - 632 * EPS))
    return table


RED = colours()


def part(u):
    if u in C:
        return 'C'
    return 'A' if u in W else u


@lru_cache(None)
def triple_rule(classes):
    """Allowed colours on each triple in G, or the complement of H for k=6.

    Results are conditional on three vertex classes. Each row gives the
    three edge colours, their probability and whether the triple is kept.
    """
    pairs = list(combinations(range(3), 2))
    probabilities = [RED.get((classes[i], classes[j]), F(0)) for i, j in pairs]
    rows = []
    for bits in product((0, 1), repeat=3):
        chance = F(1)
        for red, p in zip(bits, probabilities):
            chance *= p if red else 1 - p
        if not chance:
            continue
        if all(u in W for u in classes):
            keep = len(set(bits)) > 1 or set(classes) == set(X)
        else:
            # Exclude the triples of H that use B, D or E (section 3.1).
            parts = tuple(map(part, classes))
            keep = len(set(parts)) != 1
            for (i, j), red in zip(pairs, bits):
                if parts[i] == parts[j]:
                    target = {'A': 'BD', 'C': 'DB', 'B': 'CC', 'D': 'EE', 'E': 'AA'}
                    if parts[3 - i - j] == target[parts[i]][red]:
                        keep = False
        rows.append((bits, chance, keep))
    if sum(p for _, p, _ in rows) != 1:
        raise ValueError('Invalid triple distribution')
    return rows


def check_cliques(weights, k):
    """Every free pair is coloured independently, even for repeated classes."""
    triples = list(combinations(range(k), 3))
    cases = colourings = 0
    for labels in combinations_with_replacement(weights, k):
        cases += 1
        fixed, free = {}, []
        for i, j in combinations(range(k), 2):
            p = RED.get((labels[i], labels[j]), 0)
            if p in (0, 1):
                fixed[i, j] = int(p)
            else:
                free.append((i, j))
        tests = []
        for a, b, c in triples:
            rows = triple_rule((labels[a], labels[b], labels[c]))
            allowed = {bits for bits, _, keep in rows if keep}
            tests.append(((a, b), (a, c), (b, c), allowed))
        for bits in product((0, 1), repeat=len(free)):
            colourings += 1
            fixed.update(zip(free, bits))
            if all((fixed[x], fixed[y], fixed[z]) in ok for x, y, z, ok in tests):
                raise ValueError(f'Clique found for {labels} and {fixed}')
    print(f'k={k}: {cases:,} class multisets, {colourings:,} colourings, no clique')


def density(weights):
    """Compute the chance directly, without the paper's degree identity."""
    if min(weights.values()) <= 0 or sum(weights.values()) != 1:
        raise ValueError('Invalid weights')
    result = F(0)
    for a, b, c in product(weights, repeat=3):
        prob = sum(p for _, p, keep in triple_rule((a, b, c)) if keep)
        result += weights[a] * weights[b] * weights[c] * prob
    return result


if __name__ == '__main__':
    gains = []
    for k, weights in [(5, W), (6, W6)]:
        check_cliques(weights, k)
        gain = density(weights) - (1 - F(4, (k - 1) ** 2))
        if gain <= 0:
            raise ValueError('No improvement')
        print(f'Gain {gain} (about {float(gain):.8g})')
        gains.append(gain)
    if gains[1] != F(2, 5) ** 3 * gains[0]:
        raise ValueError('Unexpected ratio of improvements')
