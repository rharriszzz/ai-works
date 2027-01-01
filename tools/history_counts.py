"""Check Alexander Yong's 2701.00767v1 tables and selected chess traces.

Pass the path to anc/ from https://hexagonmath.org/src/2701.00767v1/files.
Reads data only. Use --chess with the optional chess==1.11.2 package.
These checks cannot establish the provenance of the samples or the full count.
"""

import argparse
import csv
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from math import comb, factorial, log10
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def table(folder, name):
    with (folder / name).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))


def earliest():
    """Win on ply seven. A diagonal needs more than three supports."""
    vertical = 7 * 6**3
    # Choose a run and order its four columns. Each intervening move
    # must leave the bottom slot in every remaining target column free.
    horizontal = 4 * factorial(4) * 4 * 5 * 6
    return vertical, horizontal


def histories(folder):
    a, b, c = [table(folder, f) for f in ('connect76.csv', 'recount.csv', 'boeck76.csv')]
    require(len(a) == len(b) == len(c) == 43, 'Expected 43 layers')
    fields = [('ply', 'ply'), ('multisets', 'multisets'), ('reachable_linefree_boards', 'boards'),
              ('linefree_histories', 'safe'), ('extensions', 'extensions'),
              ('first_wins', 'wins'), ('draws', 'draws'), ('vertical_only_histories', 'vertical')]
    outcomes = Counter()
    plies = 0
    extensions = 1
    for j, (x, y, z) in enumerate(zip(a, b, c)):
        require(all(x[k] == y[l] for k, l in fields), ('second table', j))
        require(j == int(x['ply']) == int(z['ply'])
                and x['reachable_linefree_boards'] == z['linefree_boards'], ('boards', j))
        safe, win, draw = [int(x[k]) for k in ('linefree_histories', 'first_wins', 'draws')]
        require(win + safe == extensions, ('unaccounted histories', j))
        require(draw == (safe if j == 42 else 0), ('draws', j))
        require(j > 7 or win == (sum(earliest()) if j == 7 else 0), ('early', j))
        extensions = int(x['extensions'])
        require(extensions <= 7*safe and (extensions == 0) == (j == 42), ('extensions', j))
        outcomes['first' if j % 2 else 'second'] += win
        outcomes['draw'] += draw
        plies += j * (win + draw)
    total = sum(outcomes.values())
    require(total == 83299091280724223061428426386, total)
    print('43 layers agree. First, second, draw:', *(outcomes[k] for k in ('first','second','draw')))
    print(f'{total:,} histories, mean {plies / total:.8f} plies. '
          f'2019 estimate high by {100*(834*10**26-total)/total:.4f}%.')
    return total


def rook_bound():
    """Count return walks of one side's two rooks in the paper's block.

    Collapse the states by distance from the starting pair. If d coordinates
    disagree, d moves correct one, 2*d keep d fixed, and 3*(2-d) spoil one.
    """
    paths = [1, 0, 0]
    for t in range(1, 75):
        a, b, c = paths
        paths = [b, 6*a+2*b+2*c, 3*b+4*c]
        require(sum(paths) == 6**t, t)
        p = Fraction(paths[0], 6**t)
        if t == 1:
            require(p == 0, t)
        elif t == 2:
            require(p*p == Fraction(1, 36), t)
        else:
            require(p*p < Fraction(1, 180), t)
    # Choose which gaps are short. Bound the rest by counting their
    # distinct partial sums up to 74, deliberately allowing extra gaps.
    union = 149*sum(comb(4, i)*comb(74, 4-i)*Fraction(1, 36)**i*Fraction(1, 180)**(4-i)
                    for i in range(5))
    require(union < Fraction(1, 2), 'Fivefold bound')
    bound = 6**(146+47*148) // 2**48
    require(10**5511 < bound < 10**5512, 'Rook bound')
    print(f'Union bound {float(union):.9f}. Rook count lower bound log10 {log10(bound):.6f}.')
    return union


def replay(moves):
    import chess
    board = chess.Board()
    visits = Counter()
    product = 1
    for j in range(len(moves) + 1):
        key = (board.board_fen(), board.turn, board.castling_rights,
               board.ep_square if board.has_legal_en_passant() else None)
        visits[key] += 1
        options = {m.uci(): m for m in board.legal_moves}
        others = board.occupied ^ board.kings
        # The experiment implements a restricted material test, not every
        # possible dead position. Respect its priority among stopping rules.
        material = (not others or
                    (others.bit_count() == 1 and others & (board.bishops | board.knights)) or
                    (others.bit_count() == 2 and others == board.bishops and
                     (not others & chess.BB_LIGHT_SQUARES or not others & chess.BB_DARK_SQUARES)))
        if not options:
            code = 0 if board.is_check() else 1
        elif material:
            code = 2
        elif visits[key] >= 5:
            code = 3
        elif board.halfmove_clock >= 150:
            code = 4
        else:
            code = None
        if j == len(moves):
            require(code is not None, ('unfinished', j))
            return code, product
        uci, expected = moves[j]
        require(code is None and uci in options, ('stopped or illegal', j+1))
        require(expected is None or expected == len(options), ('branching', j+1))
        product *= len(options)
        board.push(options[uci])


def traces(folder):
    rook = table(folder, 'rook_game.csv')
    require([int(r['ply']) for r in rook] == list(range(1, 7184)), 'Rook trace')
    require(replay([(r['uci'], None) for r in rook])[0] == 0, 'Mate')
    rows = table(folder, 'traces75.csv')
    products = {}
    count = 0
    for r in rows:
        moves = [(u, int(n)) for n, u in (x.split(':') for x in r['counts_and_moves'].split())]
        require(r['rule'] == '75' and len(moves) == int(r['plies']), r['id'])
        code, product = replay(moves)
        require(code == int(r['end_code']) and abs(log10(product) - float(r['log10X'])) < 1e-9, r['id'])
        products[r['id']] = product
        count += len(moves)
    require(len(rows) == len(products) == 16, 'Sample traces')
    top = [products[r['id']] for r in table(folder, 'top75.csv')[:4]]
    require(top == sorted(top, reverse=True), 'Ranking of four supplied products')
    size = 50_000_000
    low = sum(top)
    high = low + (size-4)*top[-1]
    require(all(format(Decimal(x)/size, '.5E') == '8.03823E+1345' for x in (low, high)), 'mean')
    print(f'7,183-ply mate plus {len(rows)} traces, {count:,} sampled plies. '
          f'Assuming the reported top four ranks, mean 8.03823e1345. '
          f'All other weights combined are at most {float(Fraction(high-top[0], top[0])):.5g} '
          'times the largest.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--chess', action='store_true')
    args = parser.parse_args()
    histories(args.folder)
    rook_bound()
    if args.chess:
        traces(args.folder)
