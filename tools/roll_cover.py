"""Check the tiling and shared edges in the Part 2 data of Hexagon 2612.03760v1.

Pass the path to part2_certificate.json. This checks the geometry and the
consistency inequalities for the supplied centers and radii, not the PDE.
"""
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sys

DIGEST = "5c15d30a3e20e75bc02ff08538f0d0207cb5560077f5accdf1a9b7371cd68047"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def verify(path):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "Expected the v1 Part 2 file")
    data = json.loads(raw)
    strips, boxes = data["strips"], data["boxes"]
    require(len(strips) == 40 and len(boxes) == 7691, "Unexpected cover size")
    cells = defaultdict(list)
    edges = defaultdict(lambda: ([], []))
    centers = []
    for i, b in enumerate(boxes):
        q, r = (tuple(map(Q, b[axis])) for axis in ("q", "r"))
        require(q[0] < q[1] and r[0] < r[1], "Empty rectangle")
        require(0 <= b["strip"] < 40, "Bad strip index")
        cells[b["strip"]].append((q, r))
        for axis, (fixed, span) in enumerate(((q, r), (r, q))):
            for side, x in enumerate(fixed):
                edges[axis, x][side].append((*span, i))
        coeffs = [list(map(Q, b[key])) for key in ("a0", "aq", "ar")]
        require(all(len(c) == 10 for c in coeffs), "Unexpected Fourier order")
        small, large = Q(b["roll_r0"]), Q(b["roll_r1"])
        require(0 < small < large, "Invalid radii")
        centers.append((sum(q)/2, sum(r)/2, list(zip(*coeffs)), small, large))

    for j, strip in enumerate(strips):
        a, b = map(Q, strip["q"])
        lo, hi = Q(strip["r_bot"]), Q(strip["r_top"])
        require((a,b) == (Q(180+j,200), Q(181+j,200)) and hi == Q(1,4), "Bad strip")
        # The only stationary point of (1-q^2)^2 in the domain is a strip boundary.
        endpoints = [(1-x*x)**2 for x in (a, b)]
        require(max(endpoints)+Q(1,500) < lo <= min(endpoints)+Q(1,100), "Bad join")
        cuts = {a, b}
        for (left, right), _ in cells[j]:
            require(a <= left < right <= b, "Outside strip")
            cuts.update((left, right))
        # On every open slab between consecutive cuts, check the full vertical slice.
        for x in sorted(cuts)[:-1]:
            cursor = lo
            for bottom, top in sorted(r for (l,h),r in cells[j] if l <= x < h):
                require(bottom == cursor, "Gap or overlap")
                cursor = top
            require(cursor == hi, "Incomplete slice")

    weights = [Q(21,20)**k for k in range(1,11)]

    def value(i, x, y):
        u, v, coeffs, _, _ = centers[i]
        return [a + b*(x-u) + c*(y-v) for a,b,c in coeffs]

    count, worst = 0, Q(0)
    for (axis, coord), (starts, ends) in edges.items():
        for a,b,i in starts:
            for c,d,j in ends:
                low, high = max(a,c), min(b,d)
                if low >= high:
                    continue
                count += 1
                # A norm of an affine difference attains its maximum at an endpoint.
                for t in (low, high):
                    xy = (coord,t) if axis == 0 else (t,coord)
                    delta = sum(w*abs(u-v) for w,u,v in
                                zip(weights, value(i,*xy), value(j,*xy)))
                    worst = max(worst, (delta+centers[i][3])/centers[j][4],
                                (delta+centers[j][3])/centers[i][4])
    print(f"{len(boxes)} boxes, {count} shared segments, maximum ratio {float(worst):.12f}")
    require(worst < 1, "Shared-edge inequality failed")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
