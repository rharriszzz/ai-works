"""Paired comparison for Table 1 of Tomar, Hexagon 2612.13507v1.

Run on the experiment/ directory in Zenodo 25834537. Only the questions,
answers and lengths of the stored runs are needed. No model or scoring code
from the archive is loaded. A length check alone does not certify an input.
"""
from argparse import ArgumentParser
from collections import Counter
import json
from pathlib import Path
import re


def rows(path):
    result = {}
    with path.open() as f:
        for line in f:
            item = json.loads(line)
            key = item['id']
            if key in result:
                raise ValueError('Duplicate question '+key)
            result[key] = item
    return result


def installed_ok(expected, reply):
    answers = {}
    for line in reply.splitlines():
        n, dot, tail = line.partition('. ')
        if dot and n.isdigit() and ', so ' in tail:
            answers[int(n)] = tail.rsplit(', so ', 1)[1].rstrip('.')
    return all(answers.get(i) == f'{x}: {y}' for i, (x, y) in enumerate(expected, 1))


def public_ok(expected, reply):
    # Give credit independent of order and tolerate repeated inputs.
    if '<think>' in reply and '</think>' not in reply:
        return False
    body = reply.rsplit('</think>', 1)[-1]
    body = re.split(r'Results?[^\w\n]*\n', body)[-1]
    pairs = set()
    for line in body.splitlines():
        cleaned = re.sub(r'^(?:-\s+|\d+\.\s+)', '', line.strip(' >*|`\t'))
        x, colon, y = cleaned.rpartition(':')
        if colon:
            pairs.add((x.strip(' *`'), y.strip(' *`.').lower()))
    return all((x, y.lower()) in pairs for x, y in expected)


def compare(root, study=2):
    inputs = root/'data'/'streams'/f's{study}'
    tasks, plain = (rows(inputs/name) for name in ('lists.jsonl', 'R_lists.jsonl'))
    trained = rows(root/'runs'/f'real_s{study}'/'last'/'raw'/'lists.jsonl')
    public = rows(root/'runs'/f'rules_s{study}_lists_all_1.jsonl')
    if not tasks.keys() == plain.keys() == trained.keys() == public.keys():
        raise ValueError('Mismatched task IDs')
    for key, task in tasks.items():
        if task['n'] != 50:
            continue
        want = task['rows']
        if len(want) != 50 or want != plain[key]['rows']:
            raise ValueError('Mismatched inputs or answers for '+key)
        h, p = trained[key], public[key]
        yield (installed_ok(want, h['text']), public_ok(want, p['text']),
               p['cut'], h['head']+len(h['ids']) > 4096)


def summary(results):
    return dict(pairs=len(results), installed=sum(r[0] for r in results),
                public=sum(r[1] for r in results), cut=sum(r[2] for r in results),
                long=sum(r[3] for r in results),
                ceiling=sum(r[1] or r[2] for r in results))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('experiment', type=Path)
    root = parser.parse_args().experiment
    for study in (1, 2, 3):
        pairs = list(compare(root, study))
        short = [p for p in pairs if not p[2] and not p[3]]
        print(study, summary(pairs))
        print('neither limit', summary(short), Counter(p[:2] for p in short))
