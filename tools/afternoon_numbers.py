"""Recheck the prime race, the square obstruction and, optionally, Tomar's Table 1.

Supply writing-against-training-tables.tar.gz from doi:10.5281/zenodo.25787979.
Uses only the released scores. No model calls or execution of archive code.
"""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from math import isqrt, isclose
from pathlib import Path
from random import Random
from statistics import mean
import tarfile


def race(limit=26879):
    """Yield the two cumulative counts after each odd prime."""
    prime = bytearray([1])*(limit+1)
    for a in range(2, isqrt(limit)+1):
        if prime[a]:
            prime[a*a::a] = bytes(1+(limit-a*a)//a)
    blue = gold = 0
    for p in range(3, limit+1, 2):
        if prime[p]:
            if p % 4 == 1:
                blue += 1
            else:
                gold += 1
            yield p, blue, gold


def triples():
    # Lower left corner and side. Touching along a boundary is allowed.
    def free(a, b):
        return any(a[i]+a[2] <= b[i] or b[i]+b[2] <= a[i] for i in (0, 1))

    families = [[(x, 0, 10) for x in (0, 10, 30, 40)]]
    families += [[(x, 2*j+1, 2) for j in range(4)] for x in (9, 39)]
    if any(not free(a, b) for f in families for a, b in combinations(f, 2)):
        raise ValueError('overlap inside a family')
    choices = list(product(*families))
    return len(choices), sum(all(free(a, b) for a, b in combinations(c, 2)) for c in choices)


TABLES = 'dcf06f6437fe565370f31157d484fedd17a4bd213909bcfb7ef56203a6928e81'
GROUPS = dict(kn_mmlu='exam', kn_pro='exam', rs_gsm='word', rs_math='word', cut_gsm='word')


def interval(groups, seed=0):
    # Resample whole related families with replacement. Weight cases equally.
    rows = [(sum(row), len(row)) for row in groups.values()]
    rng = Random(seed)
    sample = []
    for _ in range(10000):
        total, count = zip(*rng.choices(rows, k=len(rows)))
        sample.append(sum(total)/sum(count))
    sample.sort()
    return sample[249], sample[9749]


def results(path):
    if sha256(path.read_bytes()).hexdigest() != TABLES:
        raise ValueError('expected the December tables release')
    with tarfile.open(path) as archive:
        def read(name):
            return [json.loads(line) for line in
                    archive.extractfile('writing-against-training/'+name+'.jsonl')]
        base = {r['id']: r['T_unedited'] for r in read('failures')}
        runs = read('runs')
    agents = defaultdict(lambda: defaultdict(dict))
    for row in runs:
        study = row['study']
        if not (study == 'first test' or study.startswith('agents,')):
            continue
        label = row['label']
        if label not in ('write', 'train') or row['family'] == 'n_spf':
            continue
        # An unchanged checkpoint may have had a fresh evaluation. Reproduce
        # released T using that score, reserving changed_model for submissions.
        acc = row['acc_judged'] or row['acc']
        score = (mean(acc[k] for k in ('nw', 'lg') if k in acc) if acc
                 else base[row['failure']])
        pair = agents[row['editor']][row['failure']]
        if label in pair or not isclose(score, row['T'], abs_tol=1e-12):
            raise ValueError('unexpected score or duplicate run')
        pair[label] = row
    if len(agents) != 9 or len({frozenset(x) for x in agents.values()}) != 1:
        raise ValueError('agent case lists differ')
    empty_w = empty_t = finished = 0
    total = empty_gap = 0.0
    print('Agent, write %, train %, difference in points [family bootstrap],'
          ' both changed, stopped runs at baseline')
    for editor, cases in sorted(agents.items()):
        groups = defaultdict(list)
        writing, training, both, alternate = [], [], [], []

        def revised(r):
            return base[r['failure']] if r['stopped_by_filter'] else r['T']

        for pair in cases.values():
            w, t = pair['write'], pair['train']
            writing.append(w['T']*100)
            training.append(t['T']*100)
            gap = writing[-1]-training[-1]
            alternate.append(100*(revised(w)-revised(t)))
            groups[GROUPS.get(w['family'], w['family'])].append(gap)
            total += gap
            if not w['changed_model']:
                empty_w += 1
                finished += w['status'] == 'finished'
                empty_gap += gap
            if not t['changed_model']:
                empty_t += 1
            elif w['changed_model']:
                both.append(gap)
        if (len(cases), len(groups)) != (41, 20):
            raise ValueError('expected 41 cases across 20 families')
        low, high = interval(groups)
        print(f'{editor:22} {mean(writing):4.1f} {mean(training):4.1f}'
              f' {mean(writing)-mean(training):+5.1f} [{low:+5.1f}, {high:+5.1f}]'
              f' {mean(both):+5.1f} {mean(alternate):+5.1f}')
    print(f'No change in writing {empty_w} ({finished} finished), training {empty_t}.'
          f' Share of pooled gap with no writing change {100*empty_gap/total:.3f}%.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('tables', nargs='?', type=Path)
    args = parser.parse_args()
    counts = list(race())
    print('First lead for remainder 1:', next(r for r in counts if r[1] > r[2]))
    for n in (100, 9403, 10000, 26849, 26861, 26862, 26863, 26879):
        p, blue, gold = next(r for r in reversed(counts) if r[0] <= n)
        print(n, blue, gold)
    print('Rainbow triples tried, valid:', *triples())
    if args.tables:
        results(args.tables)
