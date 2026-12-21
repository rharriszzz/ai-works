"""Check Yuu's 64-player schedule, https://hexagonmath.org/pdf/2612.05220v2#page=2.

Table 1, CC BY 4.0. Player 63 stands for the fixed player at infinity.
Run with python3 tools/tournament_64.py. Uses only the standard library.
"""

from itertools import combinations

FIRST = (
    (0, 63), (11, 12), (30, 32), (56, 59), (3, 62), (42, 47),
    (34, 40), (14, 21), (17, 25), (49, 58), (7, 60), (33, 44),
    (10, 22), (2, 15), (6, 20), (16, 31), (35, 51), (24, 41),
    (28, 46), (38, 57), (9, 29), (1, 43), (26, 48), (27, 50),
    (13, 52), (36, 61), (8, 45), (19, 55), (18, 53), (5, 39),
    (4, 37), (23, 54),
)


def schedule():
    remaining = set(combinations(range(64), 2))
    rounds = []
    for shift in range(63):
        opponents = {}
        for a, b in FIRST:
            a = (a + shift) % 63
            b = (b + shift) % 63 if b != 63 else 63
            if a in opponents or b in opponents or a == b:
                raise ValueError(f"Invalid pairing in round {shift + 1}")
            remaining.remove(tuple(sorted((a, b))))
            opponents[a], opponents[b] = b, a
        if len(opponents) != 64:
            raise ValueError(f"Incomplete round {shift + 1}")
        rounds.append(opponents)
    if remaining:
        raise ValueError(f"{len(remaining)} missing matches")
    return rounds


def check():
    rounds = schedule()
    count = 0
    for i, j in combinations(range(len(rounds)), 2):
        player = 63
        visited = set()
        for r in (i, j) * 32:
            if player in visited:
                raise ValueError(f"Short cycle in rounds {i + 1} and {j + 1}")
            visited.add(player)
            player = rounds[r][player]
        if player != 63:
            raise ValueError(f"Open walk in rounds {i + 1} and {j + 1}")
        count += 1
    print(f"{len(rounds)} rounds, {len(rounds) * 32:,} distinct matches")
    print(f"{count:,} pairs of rounds, each a single 64-player cycle")


if __name__ == "__main__":
    check()
