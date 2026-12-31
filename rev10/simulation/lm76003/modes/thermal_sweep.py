#!/usr/bin/env -S uv run python
"""Compare the Rev 10 operating modes under identical open-board cooling."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from summarize import collect, copper_images, save_csv, solve
from sweep import HERE, OPTIONS, RUNS, case_names

AIR = {
    "open": (8, 8),
    "air12": (12, 12),
    "air16": (16, 16),
    "air24": (24, 24),
    "air48": (48, 48),
}


def operating_point(name: str, case: str) -> tuple[dict, dict]:
    """Read one LTspice log and recover the pin voltages relative to local AGND."""
    model = "mode_" + name
    row, heat = collect(model, case)
    ratio, automatic, feed, ideal = OPTIONS[name]
    log = (RUNS / model / f"{case}.log").read_text()
    readings = {
        k: float(v)
        for k, v in re.findall(r"^(\w+): .*?=([-+.eE\d]+)(?=\s|$)", log, re.MULTILINE)
    }
    row["model"] = name
    for n, coil in [(4, "L3"), (6, "L11")]:
        low = -readings[f"raw{n}max"] if feed else 0
        high = -readings[f"raw{n}min"] if feed else 0
        row[f"bias{n}_min_V"] = readings.get(f"bias{n}min", low)
        row[f"bias{n}_max_V"] = readings.get(f"bias{n}max", high)
        row[f"feed{n}_mA"] = 1000 * readings[f"feed{n}"]
        # The triangular current estimate applies to continuous operation only
        span = row[f"U{n}_span_V"]
        bus = row["bus_V"]
        ripple = bus * (span - bus) / span / (7.5 * ratio)
        mean = row[coil + "_A"]
        continuous = not ideal and (not automatic or mean > ripple / 2)
        row[coil + "_ripple_pp_A"] = ripple if continuous else ""
        row[coil + "_peak_A"] = mean + ripple / 2 if continuous else ""
    return row, heat


def main() -> None:
    """Run the same heat sources through each cooling scenario."""
    loads = {}
    records = []
    for name in OPTIONS:
        for case in case_names(name):
            row, heat = operating_point(name, case)
            assert row["max_error_pct"] < 5
            assert abs(row["board_W"] + row["socket_W"] - row["jack_W"]) < 1e-8
            if case.startswith("plug"):
                assert 43.8 < row["socket_W"] < 44
            records.append(
                {k: round(v, 8) if isinstance(v, float) else v for k, v in row.items()}
            )
            loads[name + "_" + case] = heat
    save_csv(HERE / "operating_points.csv", records)
    # A zero-loss pair bounds what reducing only the two stages could achieve
    for case in ("plugtyp", "plugmin", "plugmax"):
        lower = loads["floor_" + case].copy()
        for ref in ("U4", "U6", "L3", "L11"):
            lower[ref] = 0
        loads["zero_" + case] = lower
    rows, _ = solve(copper_images(), loads, 0.5, output_dir=RUNS, air_trials=AIR)
    results = []
    for row in rows:
        model, case = row["case"].split("_")
        results.append(
            {
                "model": model,
                "case": case,
                "h_each_W_m2K": row["front_h"],
                "board_W": round(row["source_W"], 6),
                "front_C": round(row["front_peak_K"] + 25, 4),
                "rear_C": round(row["back_peak_K"] + 25, 4),
                "x_mm": row["peak_x"],
                "y_mm": row["peak_y"],
                "max_ambient_for_45_C": round(45 - row["front_peak_K"], 4),
            }
        )
    save_csv(HERE / "surfaces.csv", results)


if __name__ == "__main__":
    main()
