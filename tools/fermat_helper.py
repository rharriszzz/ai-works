"""Inspect x.2432 in the two December 31 checking-cost finalists' Lean exports.

Run with the two uncompressed NDJSON files, in order, cost-0020 then cost-0021.
This is a comparison of two particular files, not a Lean parser or proof checker.
"""

import hashlib
import json
import mmap
from pathlib import Path
import re
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def single(data, pattern):
    """Read the unique NDJSON record containing a specific identifier."""
    matches = re.finditer(pattern, data)
    m = next(matches, None)
    require(m and next(matches, None) is None, pattern)
    i = data.rfind(b'\n', 0, m.start()) + 1
    return json.loads(data[i:data.find(b'\n', m.end())])


def inspect(path, expected_hash, old):
    with path.open('rb') as file, mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as data:
        require(hashlib.sha256(data).hexdigest() == expected_hash, 'Unexpected export')
        return trace(data, old)


def trace(data, old):
    def expr(n):
        return single(data, rb'"ie":%d(?=[,}])' % n)

    def symbol(suffix):
        return single(data, rb'"num":\{"i":%d,"pre":%d\}' % (suffix, prefix))['in']

    prefix = single(data, rb'"str":\{"pre":0,"str":"x"\}')['in']
    name, target = symbol(2432), symbol(454)
    helper = single(data, rb'"def":\{"all":\[%d\],' % name)['def']
    # Follow the function type to count arguments, independently of eta reduction.
    arg_types = []
    node = expr(helper['type'])
    while 'forallE' in node:
        arg_types.append(node['forallE']['type'])
        node = expr(node['forallE']['body'])
    arity = 3 if old else 2
    require(len(arg_types) == arity, 'Unexpected type')
    require(expr(arg_types[0])['sort'] == 0, 'P must be a proposition')
    require(expr(arg_types[-1])['bvar'] == arity - 2, 'Expected h of type P')
    if old:
        decision = expr(arg_types[1])['app']
        dec = expr(decision['fn'])['const']['name']
        require(single(data, rb'"in":%d,' % dec)['str'] == {'pre': 0, 'str': 'Decidable'}
                and expr(decision['arg'])['bvar'] == 0, 'Expected Decidable P')

    node = expr(helper['value'])
    binders = []
    while 'lam' in node:
        binders.append(node['lam']['type'])
        node = expr(node['lam']['body'])
    args = []
    while 'app' in node:
        args.append(expr(node['app']['arg'])['bvar'])
        node = expr(node['app']['fn'])
    require(node['const']['name'] == target, 'Unexpected body')
    # De Bruijn index 0 refers to the innermost bound variable.
    require(binders == (arg_types if old else arg_types[:1]), 'Unexpected lambda')
    require(args[::-1] == ([2, 0] if old else [0]), 'Unexpected forwarded arguments')

    # Follow all applications headed by this constant in the shared expression graph.
    ids = [single(data, rb'"const":\{"name":%d,' % name)['ie']]
    widths = []
    for depth in range(arity + 1):
        alternatives = b'|'.join(str(i).encode() for i in ids)
        calls = rb'"fn":(?:' + alternatives + rb')\},"ie":(\d+)\}'
        ids = [int(m[1]) for m in re.finditer(calls, data)]
        widths.append(len(ids))
    require(widths == [4] * arity + [0], f'Unexpected call counts {widths}')
    return dict(arity=arity, lambda_binders=len(binders), forwarded=args[::-1],
                call_counts=widths, expressions=len(re.findall(rb'"ie":', data)),
                applications=len(re.findall(rb'"app":', data)))


if __name__ == '__main__':
    first, second = sys.argv[1:]
    print('cost-0020', inspect(Path(first),
          '47c36cfc13cb3a9299977e342dda77303008b18ddd3da24c1e521b9361c61561', True))
    print('cost-0021', inspect(Path(second),
          'e5dc5f3e0dcbfd31e239f73dda4ac5a95b9e1c41cc62193fb2c1b96733864577', False))
