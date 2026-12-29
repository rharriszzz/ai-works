"""Inspect Sutherland's live GL(n) verification record without running Lean."""
import json
import re
from urllib.request import urlopen

from check_full_bsd import Tables

BASE = 'https://math.mit.edu/~drew/gln/'


def read(path):
    with urlopen(BASE + path, timeout=30) as response:
        return response.read().decode()


def inspect_names(config, exported):
    names = config['theorem_names']
    extra = set(exported) - set(names)
    axioms = set(config['permitted_axioms'])
    if (len(set(names)) != len(names) or len(set(exported)) != len(exported)
            or not set(names) <= set(exported) or not axioms <= extra):
        raise ValueError('Review duplicates or omissions in the published files')
    main = [n for n in names if n.startswith('Results.')]
    print(len(names), 'targets,', len(main), 'in Results,', len(names)-len(main), 'auxiliary')
    print(len(exported), 'export names, including', len(axioms), 'permitted axioms')
    print('Other export names:', ', '.join(sorted(extra - axioms)))
    return main


def main():
    html = read('')
    parser = Tables()
    parser.feed(html)
    table, = (t for t in parser.tables if t and t[0][:3] ==
              ['Challenge', 'challenge export', 'comparator'])
    stamp = re.search('Page last updated [^<.]+', html)
    print(stamp[0] if stamp else BASE)
    for label, value in zip(*table, strict=True):
        print(label, value)
    names = inspect_names(json.loads(read('challenge/comparator.json')),
                          read('challenge/names-Results.txt').splitlines())
    if any(name not in html for name in names):
        raise ValueError('At least one Results name is missing from the page')


if __name__ == '__main__':
    main()
