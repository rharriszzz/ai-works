"""Check Christopher Hamilton's two R(6,8) witnesses, Hexagon 2612.04069v1.

Run python3 tools/ramsey_68.py to fetch the two text matrices, or pass the
directory containing witness_n136_primary.txt and witness_n136_alt.txt.
Data by Christopher Hamilton, CC BY 4.0, https://doi.org/10.5281/zenodo.25392679.
"""

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

BASE = ("https://raw.githubusercontent.com/hamiltoneyeinc/verified-research/"
        "072d027d8b41277035abeeda0606d5e7c818796d/experiments/ramsey-r68-n136/witnesses/")
HASHES = {
    "primary": "93c232b9ada226cdf4c072fd697b6bad2e4ae9cef25c7dcae51e94f0b29f9261",
    "alt": "d7f102513153250a1287e28bc8fba13f5ec5a7b1b487d38cb3617c95579d3d46",
}


def read_graph(name, directory):
    filename = f"witness_n136_{name}.txt"
    if directory:
        data = (directory / filename).read_bytes()
    else:
        with urlopen(BASE + filename, timeout=20) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != HASHES[name]:
        raise ValueError(f"Unexpected file contents for {name}")
    rows = data.decode("ascii").splitlines()
    if len(rows) != 136 or any(len(r) != 136 or set(r) - set("01") for r in rows):
        raise ValueError("Expected a binary 136 by 136 matrix")
    for i, row in enumerate(rows):
        if row[i] != "0" or any(row[j] != rows[j][i] for j in range(i)):
            raise ValueError("Expected a symmetric matrix with zero diagonal")
    red = [int(r[::-1], 2) for r in rows]
    blue = [((1 << len(rows)) - 1) ^ (1 << i) ^ mask for i, mask in enumerate(red)]
    return red, blue


def cliques(neighbors, size):
    """Count in increasing vertex order, keeping only common neighbors."""
    def count(available, needed):
        if needed == 1:
            return available.bit_count()
        total = 0
        while available.bit_count() >= needed:
            bit = available & -available
            available ^= bit
            total += count(available & neighbors[bit.bit_length() - 1], needed - 1)
        return total

    return count((1 << len(neighbors)) - 1, size)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path)
    directory = parser.parse_args().directory
    edge_counts = set()
    for name in HASHES:
        red, blue = read_graph(name, directory)
        edges = cliques(red, 2)
        edge_counts.add(edges)
        print(f"{name} has {edges:,} red edges")
        for color, graph, target in (("red", red, 6), ("blue", blue, 8)):
            close, forbidden = (cliques(graph, k) for k in (target - 1, target))
            print(f"  {color} K{target-1} = {close:,}, K{target} = {forbidden:,}")
            if forbidden or not close:
                raise ValueError(f"Unexpected clique count for {name} in {color}")
    if len(edge_counts) != 2:
        raise ValueError("Distinctness by edge count failed")
    print("Both examples establish R(6,8) >= 137.")


if __name__ == "__main__":
    main()
