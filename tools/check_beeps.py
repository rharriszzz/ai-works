"""Repeat the finite check using the two original .tm files, separate from Lean.

Pass the lean/ directory of nikat/ai-math-results, revision b623f64e,
under results/pa-beepers. This reads data only. No Lean installation needed.
"""
import argparse
from pathlib import Path
import re


def read_table(path, size):
    start, *lines = path.read_text().splitlines()
    if start != 'entry=22' or len(lines) != size:
        raise ValueError(f'Unexpected table header or length in {path}')
    table = []
    for state, line in enumerate(lines):
        number, left, right = line.split()
        if int(number) != state:
            raise ValueError(line)
        for op in (left, right):
            if not re.fullmatch('[01][LR][0-9]+', op) or int(op[2:]) >= size:
                raise ValueError(op)
        table.append((left, right))
    return table


def run(table, limit):
    moves = [[(int(op[0]), 1 if op[1] == 'R' else -1, int(op[2:]))
              for op in row] for row in table]
    head, state, ones = 0, 22, set()
    for index in range(limit):
        bit = int(head in ones)
        write, step, target = moves[state][bit]
        signal = (state == 22 and bit == 0) if len(table) == 25 else target == 25
        if signal:
            yield index
        (ones.add if write else ones.discard)(head)
        head += step
        state = target


def check(directory):
    small, large = [read_table(directory / f'Guard{n}.tm', n) for n in (25, 26)]
    page = Path(__file__).resolve().parents[1] / 'calendar/beeps/index.html'
    if re.findall(r"'([01][LR]\d+) ([01][LR]\d+)'", page.read_text()) != small:
        raise ValueError('The interactive table differs from Guard25.tm')
    # Lemma 2. Check all 52 moves, including those outside the finite run.
    project = lambda q: 23 if q == 25 else q
    for q, row in enumerate(large):
        for bit, op in enumerate(row):
            dest = int(op[2:])
            if (op[:2] + str(project(dest)) != small[project(q)][bit]
                    or (dest == 25) != (project(q) == 22 and bit == 0)):
                raise ValueError((q, bit, op))
    print('All 52 transitions project correctly. The browser uses the same 25 rows.')
    for table in (small, large):
        hits = list(run(table, 2_000_000))
        if hits != [0, 20, 2412]:
            raise ValueError(hits)
        print(f'Guard{len(table)} signals, first 2,000,000 moves: {hits}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    check(parser.parse_args().directory)
