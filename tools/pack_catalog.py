"""Convert Matthew Badger's square-packing-catalog v0.2.0 to the calendar format.

Usage: python3 tools/pack_catalog.py /path/to/square-packing-catalog/formulas
Original data (L9.json, L10.json, L11.json), copyright Matthew Badger:
https://github.com/matthew-badger/square-packing-catalog/tree/main/formulas
CC BY 4.0 https://creativecommons.org/licenses/by/4.0/
Keep the terms, separation orders and examples. Omit the canonical positions.
"""

import json
from pathlib import Path
import sys

HEADER = """// Adapted from Matthew Badger, square-packing-catalog v0.2.0 (CC BY 4.0).
// https://github.com/matthew-badger/square-packing-catalog/tree/main/formulas
// See tools/pack_catalog.py for format, license and reproduction.
const catalog="""


def compact(entry, n):
    # For each pair i < j encode left, right, below, above as four bits.
    pairs = {(i, j): 0 for i in range(n) for j in range(i+1, n)}
    for order, bit in [('H', 1), ('V', 4)]:
        for a, b in entry['orders'][order]:
            pairs[min(a, b), max(a, b)] |= bit if a < b else 2 * bit
    assert all(pairs.values())
    masks = [sum(1 << index for index in term) for term in entry['terms']]
    return [masks, ''.join(format(value, 'x') for value in pairs.values()), entry['witness']]


def convert(folder):
    output = {}
    for n, count in [(9, 150), (10, 1116), (11, 8218)]:
        entries = json.loads((folder / f'L{n}.json').read_text())['strategies']
        assert len(entries) == count
        assert all(x['id'] == f'{n}.{i+1}' for i, x in enumerate(entries))
        output[n] = [compact(x, n) for x in entries]
    return HEADER + json.dumps(output, separators=(',', ':')).replace(']],[[', ']],\n[[') + ';\n'


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1] / 'calendar/packing/catalog.js'
    path.write_text(convert(Path(sys.argv[1])))
