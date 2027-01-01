#!/usr/bin/env -S uv run python
"""Compare four rows of underside heatsinks using the Rev 10 six-layer solver."""

import sys
from math import hypot

from run_cases import THERMAL

sys.path.insert(0, str(THERMAL))
from board_model import HOLES, pads
from summarize import HERE, RUNS, SWITCHES, collect, copper_images, save_csv, solve

GRID = [(x, y) for x in (42, 64.5, 87, 109.5) for y in (22, 44.5, 67, 89.5)]
EIGHT = [(x, y) for x, y in GRID if x in (42, 87)]
TRIALS = {
    "bare": (60, []),
    "grid60": (60, GRID),
    "eight60": (60, EIGHT),
    "grid100": (100, GRID),
    "grid30": (30, GRID),
}


def check_positions() -> None:
    """Screen 14 mm bases against through-hole pad boxes and 7 mm washers."""
    sites = pads()
    for x, y in GRID:
        for ref in ("J1", "J2", "J3", "J4", "J5", "J6", "SW1", "SW2"):
            for _, cx, cy, w, h, _ in sites[ref]:
                dx = max(0, abs(cx - x) - w / 2 - 7)
                dy = max(0, abs(cy - y) - h / 2 - 7)
                assert hypot(dx, dy) > 6.3
        for cx, cy in HOLES:
            assert hypot(max(0, abs(cx - x) - 7), max(0, abs(cy - y) - 7)) > 3.5


def estimate_monitor_heat(base: dict[str, float], iq: float) -> dict[str, float]:
    """Estimate incremental monitor and bias heat at existing pad sites."""
    heat = base.copy()
    current = (base["R250"] / 47) ** 0.5 + 10 * (iq - 0.000065) + 0.0005
    for ref in ("R250", "R251"):
        heat[ref] = current**2 * 47
    heat["U35"] = (19 - 0.38 - 5 - 94 * current) * current + 1.4 * 10 * iq + 0.0005 * 5
    for ref, v in zip(
        (20, 21, 22, 23, 51, 24, 25, 26, 27, 52),
        (0, 0, 0, 0, 0, 3.3, 5, 12, 15, 9),
        strict=True,
    ):
        heat[f"U{ref}"] = (3.6 + v) * iq
    return heat


def main() -> None:
    """Save both faces and check the bare reference against the Rev 10 study."""
    check_positions()
    loads = {
        f"{model}_{case}": collect(model, case)[1]
        for model in ("bias", "curve")
        for case in ("idle", "plugtyp")
    }
    for case in ("idle", "plugtyp"):
        for label, iq in (("typ", 0.0025), ("max", 0.0032)):
            loads[f"monitor_{label}_{case}"] = estimate_monitor_heat(
                loads[f"bias_{case}"], iq
            )
    rows, _ = solve(copper_images(), loads, 0.5, output_dir=RUNS, rear_trials=TRIALS)
    results = []
    for row in rows:
        assert abs(row["source_W"] - row["front_W"] - row["back_W"]) < 1e-6
        if row["environment"] == "bare" and row["case"] == "bias_plugtyp":
            assert abs(row["front_peak_K"] - 32.641) < 0.01
        results.append(
            {
                "case": row["case"],
                "array": row["environment"],
                "W": round(row["source_W"], 5),
                "front_C": round(row["front_peak_K"] + 25, 3),
                "rear_C": round(row["back_peak_K"] + 25, 3),
                "sensor_C": round(max(row[s] for s in SWITCHES) + 25, 3),
                "x_mm": row["peak_x"],
                "y_mm": row["peak_y"],
            }
        )
    save_csv(HERE / "rear_array.csv", results)


if __name__ == "__main__":
    main()
