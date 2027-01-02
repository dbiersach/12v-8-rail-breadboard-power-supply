#!/usr/bin/env -S uv run python
"""Test localized extra dissipation using superposition on the linear PCB model."""

import numpy as np
from compare_sites import PAIRS, TARGETS, XY, read_site, write_table
from fields import AIR, HERE, RUNS, SINK, collect, copper_images, read_csv, solve


def main() -> None:
    """Add 0.5 W at one converter while holding the installed heatsinks fixed."""
    centers = [
        (float(row["Front_X_from_left_mm"]), float(row["Front_Y_from_bottom_mm"]))
        for row in read_csv(HERE.parents[2] / "mechanical/heatsink-positions.csv")
    ]
    reference = collect("bias", "plugtyp")[1]
    loads = {}
    for part in TARGETS.values():
        heat = reference.copy()
        heat[part] += .5
        loads[f"extra_{part}"] = heat
    settings = {"fitted": {ref: (*XY[ref], 0) for ref in PAIRS}}
    for site in read_csv(HERE / "locations.csv"):
        settings.setdefault(site["screen"], {})[site["sensor"]] = (
            float(site["best_x"]), float(site["best_y"]), int(site["angle"])
        )
    layers = copper_images()
    rows = []
    for group in ("open", "guard"):
        _, fields = solve(
            layers, loads, .5, output_dir=RUNS,
            rear_trials={"open": (SINK[group], centers)},
            air_trials={"open": AIR[group]}, bond_mm=20,
        )
        for case, field in fields.items():
            surface = field[0].reshape(1, -1)
            row = dict(environment=group, source=case, peak_C=round(30+np.nanmax(surface), 3))
            for label, positions in settings.items():
                highest = max(read_site(ref, positions[ref], surface)[0] for ref in PAIRS)
                row[label+"_C"] = round(30+highest, 3)
            rows.append(row)
    write_table("local_heat.csv", rows)


if __name__ == "__main__":
    main()
