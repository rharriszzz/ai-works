"""Recount Sutherland's published Family 387 table. Does not run Lean."""
from html.parser import HTMLParser
import re
from urllib.request import urlopen

URL = 'https://math.mit.edu/~drew/full-bsd/'


class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.tables.append([])
        elif tag == 'tr':
            self.tables[-1].append([])
        elif tag in ('td', 'th'):
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.extend(data.split())

    def handle_endtag(self, tag):
        if tag in ('td', 'th'):
            self.tables[-1][-1].append(' '.join(self.cell))
            self.cell = None


def check_table(html):
    parser = Tables()
    parser.feed(html)
    checks, = (table for table in parser.tables if table and
               table[0][:3] == ['Challenge', 'challenge export', 'comparator'])
    labels, *rows = checks
    if len(rows) != 11 or len(labels) != 9 or any(len(r) != 9 for r in rows):
        raise ValueError('Challenge table has changed. Inspect the register.')
    results = {}
    for title, *cells in rows:
        name = title.split()[0]
        results[name] = {key: value for key, value in zip(labels[1:], cells)
                         if not value.startswith('pass exit 0')}
    if len(results) != len(rows):
        raise ValueError('Duplicate challenge names')
    return results


if __name__ == '__main__':
    with urlopen(URL, timeout=20) as response:
        html = response.read().decode()
    stamp = re.search(r'Page last updated [^<.]+', html)
    print(stamp[0] if stamp else URL)
    results = check_table(html)
    for name, remaining in results.items():
        print(f'{name} {8-len(remaining)}/8', remaining or '')
    print(f'{88-sum(map(len, results.values()))}/88 posted passes')
