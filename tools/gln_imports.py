"""Check Conway's import counts and match his reported hashes to MIT.

Compare two Lean headers by default, or all 649 with a source checkout.
No proof checker runs here.
Usage from the repository root: python3 tools/gln_imports.py
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import json
import re
from urllib.request import urlopen

MIT = "https://math.mit.edu/~drew/gln/"
RAW = "https://raw.githubusercontent.com/"
ARCHIVE = RAW + "claytonconway/gln-verification/f0801cdce15f385a3d8c4c39f15632b6de19b967/"
SOURCE = RAW + "constantterm/gln/9924a353b78b2920c20fdf585ae0e302d6206451/"
PREFIX = "GaussianModel.Foundations."
TOP = PREFIX + "RiemannHypothesisAndCodes"
ASSEMBLY = PREFIX + "Assembly.RiemannHypothesis"
EXAMPLE = PREFIX + "CategoriesAndStructures.Example"


def reach(nodes, start, omit=None):
    """Follow local imports, optionally ignoring a single edge."""
    seen = set()
    todo = [start]
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo.extend(dep for dep in nodes[name]["local_imports"] if (name, dep) != omit)
    return seen


def read(url):
    with urlopen(url, timeout=35) as response:
        return response.read()


def check_imports(nodes, name, source):
    """Match the single-import lines used in this snapshot, including Mathlib."""
    local, library = [], []
    for line in source.splitlines():
        if re.search(r"\bimport\b", line):
            match = re.fullmatch(r"import ((?:GaussianModel|Mathlib)[.\w]*)\s*", line)
            if not match:
                raise ValueError(f"Unrecognized import in {name}: {line}")
            dep = match[1]
            (library if dep.startswith("Mathlib") else local).append(dep)
    if (sorted(local) != sorted(nodes[name]["local_imports"]) or
            sorted(library) != sorted(nodes[name]["mathlib_imports"])):
        raise ValueError(f"Recheck direct imports of {name}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="local gln root at commit 9924a353")
    args = parser.parse_args()
    reported = read(ARCHIVE + "verification/README.md").decode()
    challenge = read(MIT + "challenge/Challenge.lean")
    sums = read(MIT + "exports/SHA256SUMS").decode().splitlines()
    hashes = {name: digest for digest, name in map(str.split, sums)}
    hashes["Challenge.lean"] = sha256(challenge).hexdigest()
    for name in ["Challenge.lean", "Results-challenge.ndjson", "Results-solution.ndjson"]:
        if not any(name in line and hashes[name] in line for line in reported.splitlines()):
            raise ValueError(f"Check {name} against Conway's recorded hash")
        print(name, hashes[name], "matched")

    nodes = json.loads(read(ARCHIVE + "track2-rh-blueprint/rh_dag.json"))["nodes"]
    names = nodes if args.source else [TOP, ASSEMBLY]
    for name in names:
        path = name.replace(".", "/") + ".lean"
        source = ((args.source / path).read_text(encoding="utf-8") if args.source
                  else read(SOURCE + path).decode())
        check_imports(nodes, name, source)
    print(f"Checked the import lists of {len(names)} files")
    before = reach(nodes, ASSEMBLY)
    after = reach(nodes, ASSEMBLY, (ASSEMBLY, EXAMPLE))
    removed = before - after
    print(f"{len(removed)} files drop out, including these outside CategoriesAndStructures:")
    for name in sorted(removed):
        if not name.startswith(PREFIX + "CategoriesAndStructures."):
            print(name)
    for label, start, edge in [
        ("Top file", TOP, None),
        ("Assembly", ASSEMBLY, None),
        ("Assembly without the direct example import", ASSEMBLY, (ASSEMBLY, EXAMPLE)),
    ]:
        files = reach(nodes, start, edge)
        print(f"{label}: {len(files)} local files, {sum(nodes[k]['lines'] for k in files):,} recorded lines")


if __name__ == "__main__":
    main()
