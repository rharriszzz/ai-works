"""Replay Naskręcki's 18 squares and test a one-square deletion.

Coordinates from https://hexagonmath.org/2612.06705v1. The positive imaginary
axis points north. All coordinates in these runs are small exact integers.
"""
SEED = {complex(x, y) for x, y in [
    (-5, -8), (-3, -8), (-2, -7), (-1, -5), (-1, -4), (0, -3),
    (1, -11), (1, -10), (2, -10), (2, -6), (2, -2), (3, -7),
    (4, -10), (4, -9), (4, -6), (4, -5), (6, -12), (6, -11)]}
LAST = 6-12j


def walk(black):
    pos, heading = -2-9j, -1
    while True:
        yield pos, heading
        if pos in black:
            heading *= 1j
            black.remove(pos)
        else:
            heading *= -1j
            black.add(pos)
        pos += heading


def check_spiral(pairs=128):
    black = SEED.copy()
    ant = walk(black)
    m = 0
    for step, (pos, heading) in enumerate(ant):
        if step < 625:
            assert pos != LAST
        if step == 625:
            assert (pos, heading) == (LAST, 1j) and pos in black
        if step == 809 + 1176*m + 256*m*m:
            assert (pos, heading, len(black)) == (-4*m + 4j*m, 1j, 127 + 152*m)
            if m == pairs:
                return step, pos, len(black)
            m += 1


def check_highway():
    """Certify the translated 104-step path after removing (6, -12)."""
    black = SEED - {LAST}
    ant = walk(black)
    for step in range(1874):
        pos, heading = next(ant)
        if step == 626:
            assert (pos, heading) == (7-12j, 1)
    start, direction = next(ant)
    initial = black.copy()
    pos = start
    footprint = set()
    for _ in range(104):
        footprint.add(pos)
        pos, heading = next(ant)
    shift = pos - start
    assert shift == 2-2j and heading == direction
    flips = initial ^ black
    required = initial & footprint

    # At the start of copy k, in its own coordinates, initial ink has
    # shifted back k times. Earlier copies contribute exactly the XOR
    # of flips shifted back 1 through k times, assuming they matched.
    # Equality on the footprint forces every turn by determinism.
    left = min(p.real for p in footprint)
    right = max(p.real for p in initial | footprint)
    earlier = set()
    k = 0
    while True:
        ink = {p - k*shift for p in initial}
        assert ((ink ^ earlier) & footprint) == required
        if right - k*shift.real < left:
            # All subsequent initial ink and added terms are left of
            # the footprint, so this same comparison holds forever.
            return start, direction, shift, k
        k += 1
        earlier ^= {p - k*shift for p in flips}


if __name__ == '__main__':
    print('18 squares, steps / position / black after 128 pairs', check_spiral())
    print('17 squares, start / heading / drift / last index checked', check_highway())
