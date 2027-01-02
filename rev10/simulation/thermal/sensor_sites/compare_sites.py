#!/usr/bin/env -S uv run python
"""Compare translated temperature-switch footprints on fixed Rev 10 copper."""

import csv
from pathlib import Path

import numpy as np
from fields import AIR, CASES, HERE, RUNS, read_csv
from board_model import contact, pads
from heat_sources import XY

LANDS = pads()
PAIRS = {"U14": "C90", "U15": "C91", "U16": "C92", "U19": "C93"}
TARGETS = {"U14": "U12", "U15": "U6", "U16": "U4", "U19": "U5"}


def placements(ref: str, clearance: str) -> list:
    """Search the 0.25 mm grid around each converter with its sensor and bypass."""
    x, y = XY[TARGETS[ref]]
    with (RUNS / "obstacles.csv").open() as stream:
        obstacles = []
        for name, left, bottom, w, h in csv.reader(stream):
            if name in (ref, PAIRS[ref]):
                continue
            if name in ("track", "via") and clearance == "courtyards":
                continue
            a, b, width, height = map(float, (left, bottom, w, h))
            if a + width < x - 15 or a > x + 15 or b + height < y - 15 or b > y + 15:
                continue
            gap = .2 if name in ("track", "via") else .05
            obstacles.append((a-gap, b-gap, a+width+gap, b+height+gap))
    sites = []
    for angle in [0, 90, 180, 270]:
        dx, dy = {0: (2.7, 0), 90: (0, 2.7), 180: (-2.7, 0), 270: (0, -2.7)}[angle]
        xx, yy = np.meshgrid(np.arange(-10, 10.01, .25)+x, np.arange(-10, 10.01, .25)+y)
        free = (xx-x)**2+(yy-y)**2 <= 100
        for a, b, w, h in [(xx, yy, 2.75, 2.19), (xx+dx, yy+dy, 1.55, 3.05)]:
            if angle % 180:
                w, h = h, w
            free &= (a-w/2>1) & (a+w/2<184) & (b-h/2>1) & (b+h/2<114)
            for x1, y1, x2, y2 in obstacles:
                free &= (a+w/2<x1) | (a-w/2>x2) | (b+h/2<y1) | (b-h/2>y2)
        sites.extend(zip(xx[free], yy[free], [angle]*int(free.sum())))
    return sites


def read_site(ref: str, site: tuple, surfaces: np.ndarray) -> np.ndarray:
    """Average the fixed surface field over all six translated lands."""
    x, y, angle = site
    lands = []
    for pin, cx, cy, width, height, net in LANDS[ref]:
        dx, dy = cx-XY[ref][0], cy-XY[ref][1]
        for _ in range(angle//90):
            dx, dy = -dy, dx
            width, height = height, width
        lands.append((pin, x+dx, y+dy, width, height, net))
    index, weights = contact(lands, .5, ref)
    return surfaces[:, index] @ weights


def write_table(name: str, rows: list[dict]) -> None:
    """Save the compact comparison with coordinates in millimeters."""
    path = HERE / name
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path}")


def main() -> None:
    """Rank each switch by its average reading over equally weighted scenarios."""
    keys, layers = [], []
    for env in AIR:
        with np.load(RUNS / f"{env}.npz") as archive:
            for case in archive.files:
                keys.append((env, case))
                layers.append(archive[case][0].ravel())
    surfaces = np.stack(layers)
    peak = np.nanmax(surfaces, axis=1)
    base = {ref: read_site(ref, (*XY[ref], 0), surfaces) for ref in PAIRS}
    reference = np.max(list(base.values()), axis=0)
    expected = read_csv(HERE.parents[1] / "lm76003/installed_sinks.csv")
    for row in expected:
        i = keys.index((row["environment"], row["load"]))
        ambient = float(row["ambient_C"])
        assert abs(peak[i]+ambient-float(row["front_C"])) < .002
        assert abs(reference[i]+ambient-float(row["hottest_sensor_pad_C"])) < .002
    sites, results = [], []
    for label in ("clear", "courtyards"):
        readings = {}
        for ref in PAIRS:
            choices = placements(ref, label)
            best = (*XY[ref], 0)
            readings[ref] = base[ref]
            for site in choices:
                sample = read_site(ref, site, surfaces)
                if sample.mean() > readings[ref].mean():
                    readings[ref] = sample
                    best = site
            key = keys.index(("open","bias_plugtyp"))
            sites.append(dict(
                screen=label, sensor=ref, capacitor=PAIRS[ref], target=TARGETS[ref],
                count=len(choices), fitted_x=XY[ref][0], fitted_y=XY[ref][1],
                best_x=best[0], best_y=best[1], angle=best[2],
                full_before_C=round(base[ref][key]+25,3), full_after_C=round(readings[ref][key]+25,3),
            ))
        best_all = np.max(list(readings.values()), axis=0)
        for i,(env, case) in enumerate(keys):
            for ambient in (25,30):
                results.append(dict(screen=label, environment=env, load=case, ambient_C=ambient,
                    front_C=round(peak[i]+ambient,3), fitted_C=round(reference[i]+ambient,3),
                    candidate_C=round(best_all[i]+ambient,3), gain_C=round(best_all[i]-reference[i],3),
                    remaining_gap_C=round(peak[i]-best_all[i],3)))
    write_table("locations.csv", sites)
    write_table("readings.csv", results)


if __name__ == "__main__":
    main()
