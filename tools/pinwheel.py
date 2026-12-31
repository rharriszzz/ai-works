"""Count every prefix directly, independently of the calendar's countdown solver.

Pass Cahill's optional zip from https://hexagonmath.org/src/2612.13336v1
to check the compressed upper bound too. No downloaded code is run here.
"""

import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import re
from zipfile import ZipFile


PERIODS = '34567'
JALAN = '3453673453643753463573463543763453'  # arXiv:2612.45509v1, Example 7.1
SWAPS = (2, 17, 32)  # one-based left ends


def choices(word):
    """A worker with period p cannot appear among the previous p-1 shifts."""
    return [p for p in PERIODS if p not in word[1-int(p):]]


def enumerate_prefixes():
    frontier = ['']
    counts = []
    longest = {}
    while frontier:
        counts.append(len(frontier))
        for word in frontier:
            if word:
                longest[word[0]] = len(word)
        previous = frontier
        frontier = [w+p for w in previous for p in choices(w)]
    return counts, longest, previous


def variants():
    for flip in product([False, True], repeat=len(SWAPS)):
        word = list(JALAN)
        for swap, i in zip(flip, SWAPS):
            if swap:
                word[i-1], word[i] = word[i], word[i-1]
        yield ''.join(word)


def check_certificate(text):
    """Read the literal table from Pinwheel.lean and verify each relaxation."""
    table = {}
    block = text.split('def certificate : List Entry := [', 1)[1].split('\n]', 1)[0]
    for line in block.strip().splitlines():
        match = re.fullmatch(r'⟨(\d+), (\d+), \[(.*)\]⟩,?', line.strip())
        if not match:
            raise ValueError(line)
        rank, code, edges = match.groups()
        code = code.zfill(5)
        if len(code) != 5 or code in table:
            raise ValueError(code)
        targets = {}
        for edge in re.split(r',\s*(?=\()', edges) if edges else []:
            pair = re.fullmatch(r'\((\d+),\s*(\d+)\)', edge)
            if not pair or int(pair[1]) in targets:
                raise ValueError(edge)
            targets[int(pair[1])] = pair[2].zfill(5)
        table[code] = int(rank), targets
    for code, (rank, targets) in table.items():
        if set(targets) != {i for i, d in enumerate(code) if d == '0'}:
            raise ValueError(f'Incomplete choices at {code}')
        for chosen, dest in targets.items():
            after = [j+2 if j == chosen else max(0, int(d)-1)
                     for j, d in enumerate(code)]
            if dest not in table or table[dest][0] >= rank:
                raise ValueError(f'No rank decrease from {code} to {dest}')
            if any(int(d) > a for d, a in zip(dest, after)):
                raise ValueError(f'Target {dest} is too restrictive after {code}')
    return len(table), sum(len(t) for _, t in table.values()), table['00000'][0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, nargs='?')
    args = parser.parse_args()
    counts, longest, words = enumerate_prefixes()
    print('Counts by length, starting with the empty roster:', counts, 0)
    print('Longest by first worker:', longest)
    if sorted(variants()) != words:
        raise ValueError('The independent swaps do not give the exact list')
    print('All longest rosters:', *words, sep='\n')
    if args.archive:
        with ZipFile(args.archive) as archive:
            text = archive.read('anc/Pinwheel.lean').decode()
        result = check_certificate(text)
        print('Certificate rows, edges, root bound:', result)
        if result != (82, 162, len(counts)-1):
            raise ValueError('Unexpected certificate totals')
