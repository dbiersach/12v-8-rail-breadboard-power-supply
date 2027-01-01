#!/usr/bin/env -S uv run python
"""Estimate copper losses along each supply path."""

import csv
import heapq
import json
import math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE / "work/geometry.json").open() as f:
    data = json.load(f)


def length(net: str, start: str, end: str) -> tuple[float, float, float]:
    """Find the lowest series resistance path between two pads."""
    g = defaultdict(list)

    def link(a: tuple, b: tuple, distance: float, r: float, w: float) -> None:
        g[a].append((b, distance, r, w))
        g[b].append((a, distance, r, w))

    for line in data[net]:
        if len(line) == 5:
            continue
        z, x, y, X, Y, w = line
        if w < 0:
            for k in ["B.Cu", "In1.Cu", "In2.Cu", "In3.Cu", "In4.Cu"]:
                link(
                    ("F.Cu", x, y),
                    (k, x, y),
                    1.6,
                    0.01724 * 1.6 / (math.pi * -w * 0.02),
                    9,
                )
        else:
            d = math.hypot(x - X, y - Y)
            link(
                (z, x, y),
                (z, X, Y),
                d,
                0.01724 * d / (w * (0.07 if z in ("F.Cu", "B.Cu") else 0.035)),
                w,
            )
    for line in data[net]:
        if len(line) == 6:
            continue
        ref, x, y, w, h = line
        for z, X, Y in list(g):
            if z == "F.Cu" and abs(X - x) <= w / 2 and abs(Y - y) <= h / 2:
                link((ref, 0, 0), (z, X, Y), 0, 0, 9)
    for line in data[net]:
        if len(line) == 5 or line[-1] <= 0:
            continue
        z, x, y, X, Y, w = line
        for layer, i, j in list(g):
            if layer != z:
                continue
            dx, dy = X - x, Y - y
            u = ((i - x) * dx + (j - y) * dy) / (dx * dx + dy * dy)
            if 0 <= u <= 1 and math.hypot(i - x - u * dx, j - y - u * dy) < w / 2:
                for a, b in ((x, y), (X, Y)):
                    d = math.hypot(i - a, j - b)
                    link(
                        (z, i, j),
                        (z, a, b),
                        d,
                        0.01724 * d / (w * (0.07 if z in ("F.Cu", "B.Cu") else 0.035)),
                        w,
                    )
    q = [(0, (start, 0, 0), 0, 9)]
    seen = set()
    while q:
        r, a, total, w = heapq.heappop(q)
        if a in seen:
            continue
        seen.add(a)
        if a[0] == end:
            return (r, total, w)
        for b, y, x, t in g[a]:
            heapq.heappush(q, (r + x, b, total + y, min(t, w)))
    raise ValueError((net, start, end))


rows = []
for j, (a, b) in enumerate([(1, 8), (2, 7), (9, 10), (3, 6), (4, 5)]):
    for s, i in enumerate((a, b)):
        rail = next(
            n
            for n in data
            if n.endswith(f"_J{j + 2}") and n.startswith("-" if s else "+")
        )
        q = 503 + 10 * j + 5 * s
        paths = [
            length(rail, f"R{199 + i}.2", f"Q{q}.3"),
            length(f"CS{i}", f"Q{q}.2", f"Q{q + 1}.2"),
            length(f"LOAD{i}", f"Q{q + 1}.3", f"J{j + 2}.{1 if s else 3}"),
        ]
        print(rail, [(round(r, 1), round(d, 1), w) for r, d, w in paths])
        rows.append(
            [
                rail,
                i,
                round(sum(t[1] for t in paths), 2),
                min(t[2] for t in paths),
                round(sum(t[0] for t in paths), 2),
            ]
        )
with open(HERE / "verification/routes.csv", "w", newline="") as f:
    o = csv.writer(f)
    o.writerow(["rail", "channel", "route_mm", "minimum_width_mm", "series_mohm_20C"])
    o.writerows(rows)

with (HERE / "verification/return_routes.csv").open("w", newline="") as stream:
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(
        ["net", "contact", "drain", "route_mm", "minimum_width_mm", "series_mohm_20C"]
    )
    for j in range(2, 12):
        net = f"RET{j}"
        contact = f"J{j}.2" if j < 7 else f"J7.{j - 6}"
        drain = f"Q{(610 if j < 7 else 640) + j}.3"
        resistance, distance, width = length(net, contact, drain)
        out.writerow(
            [net, contact, drain, round(distance, 3), width, round(resistance, 4)]
        )
