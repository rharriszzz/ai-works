"""Count project source files in Luke Sernau's December 18 Lean release.

Read the pinned GitHub archive without extracting or executing it. Pass a
local copy of the tar.gz as the sole argument to repeat the counts offline.
This is a source comparison, not a Lean build or proof check.
"""

import argparse
from pathlib import Path
import tarfile
from urllib.request import urlopen

REV = "6b1a33c1a32933e35fb9584b09ac00f74f4eea16"
URL = "https://codeload.github.com/lsernau/abc-lean/tar.gz/" + REV


def read_sources(stream):
    edges, lengths = {}, {}
    prefix = "abc-lean-" + REV + "/src/"
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            if not (member.isfile() and member.name.startswith(prefix)
                    and member.name.endswith(".lean")):
                continue
            module = member.name[len(prefix):-5].replace("/", ".")
            lines = archive.extractfile(member).read().decode().splitlines()
            lengths[module] = len(lines)
            # This snapshot uses single-module import lines.
            edges[module] = set()
            for line in lines:
                line = line.partition("--")[0].strip()
                if line.startswith("import "):
                    _, dep = line.split()
                    if dep.split(".")[0] != "Mathlib":
                        edges[module].add(dep)
    return edges, lengths


def reachable(edges, root):
    pending, seen = [root], set()
    while pending:
        name = pending.pop()
        if name not in seen:
            seen.add(name)
            pending.extend(edges[name])
    return seen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path)
    archive = parser.parse_args().archive
    with (archive.open("rb") if archive else urlopen(URL, timeout=45)) as stream:
        edges, lengths = read_sources(stream)
    abc = reachable(edges, "Theorems.Abc")
    rh = reachable(edges, "Theorems.Riemann")
    for label, modules in [
        ("abc", abc), ("Riemann", rh), ("shared", abc & rh),
        ("union", abc | rh), ("SharpMordell", reachable(edges, "Theorems.SharpMordell")),
        ("all src", lengths),
    ]:
        print(f"{label:14} {len(modules):5,} files  {sum(lengths[m] for m in modules):7,} lines")


if __name__ == "__main__":
    main()
