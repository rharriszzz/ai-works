"""Compare Barton's v2 inventory to MIT's challenge, without executing Lean.

A deliberately narrow text check for this published layout. The types of
earlier results can be repeated via type_of%. These are references in the
statements. They say nothing about dependencies in a proof term.
"""
import hashlib
import json
import re
from urllib.request import Request, urlopen

MIT = 'https://math.mit.edu/~drew/gln/challenge/'
CERT = ('https://hexagonmath.org/api/v1/works/2612.11274v2/source?path='
        'anc%2Fconstantterm_gln_challenge_spec_audit.json')


def declarations(text):
    """Extract theorem headers in the three unnested Results blocks."""
    for block in re.finditer(r'^namespace Results\n(.*?)^end Results$', text, re.M | re.S):
        for match in re.finditer(r'^theorem (\w+) : (.*?) := sorry$', block[1], re.M | re.S):
            name = 'Results.' + match[1]
            body = match[2]
            line = text.count('\n', 0, block.start(1) + match.start()) + 1
            aliases = ['Results.' + m for m in re.findall(r'type_of% @(\w+)', body)]
            nested = re.findall(r'type_of% \(([\w.]+)\s', body)
            if body.count('type_of%') != len(aliases) + len(nested):
                raise ValueError(f'Unrecognized type_of% in {name}')
            if aliases and not re.fullmatch(r'(?:\(?type_of% @\w+\)?(?: ∧ )?)+', body):
                raise ValueError(f'Mixed statement in {name}')
            yield dict(name=name, line=line, is_rollup=bool(aliases),
                       rollup_target_names=aliases, embedded_type_of_targets=nested,
                       textual_and_leaf_count=body.count('∧') + 1,
                       has_root_riemann_hypothesis='_root_.RiemannHypothesis' in body)


def compare(challenge, manifest, certificate):
    for original, key in [(challenge, 'challenge_sha256'), (manifest, 'comparator_sha256')]:
        if hashlib.sha256(original).hexdigest() != certificate[key]:
            raise ValueError(f'Source version mismatch for {key}')
    text = challenge.decode()
    names = json.loads(manifest)['theorem_names']
    rows = list(declarations(text))
    if (len(set(names)) != len(names) or
            {n for n in names if n.startswith('Results.')} != {r['name'] for r in rows}):
        raise ValueError('Manifest mismatch')
    generated = sum(bool(re.search(r'\._proof_\d+$', n)) for n in names)
    print(len(names), 'targets =', len(rows), 'Results +', len(names)-len(rows)-generated,
          'named auxiliaries +', generated, 'generated')
    refs = [n for row in rows for n in row['rollup_target_names']]
    primary = [r for r in rows if not r['is_rollup']]
    embedded = sum(len(r['embedded_type_of_targets']) for r in rows)
    print(len(primary), 'primary statements,', len(rows)-len(primary), 'combinations,',
          len(refs), 'references to', len(set(refs)), 'distinct statements,',
          embedded, 'embedded references')
    print('Explicit RH target in', [r['name'] for r in rows if r['has_root_riemann_hypothesis']])
    differences = []
    for actual, listed in zip(rows, certificate['results_theorems'], strict=True):
        for field, value in actual.items():
            if listed[field] != value:
                differences.append((actual['line'], actual['name'], field, value, listed[field]))
    return differences


if __name__ == '__main__':
    def read(url):
        with urlopen(Request(url, headers={'User-Agent': 'AIWorks-research/1.0'}), timeout=30) as response:
            return response.read()

    changes = compare(read(MIT+'Challenge.lean'), read(MIT+'comparator.json'),
                      json.loads(read(CERT)))
    print(len(changes), 'field differences (line, name, field, MIT, Barton v2)')
    for change in changes:
        print(change)
