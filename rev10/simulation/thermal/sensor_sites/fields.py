#!/usr/bin/env -S uv run python
"""Compute steady Rev 10 PCB fields for possible sensor locations."""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
sys.path.insert(0, str(HERE.parents[1] / "lm76003"))
from summarize import collect, read_csv, solve, copper_images

AIR = {"open": (8, 8), "weak": (8, 8), "guard": (5, 6)}
SINK = {"open": 37.67306, "weak": 60, "guard": 80}
CASES = ("idle", "paired50", "positive50", "plugtyp", "loss")


def main() -> None:
    """Solve each environment separately to retain the front and rear fields."""
    RUNS.mkdir(exist_ok=True)
    centers = [
        (float(row["Front_X_from_left_mm"]), float(row["Front_Y_from_bottom_mm"]))
        for row in read_csv(HERE.parents[2] / "mechanical/heatsink-positions.csv")
    ]
    assert len(set(centers)) == 16
    loads = {
        f"{model}_{case}": collect(model, case)[1]
        for model in ("curve", "bias")
        for case in CASES
    }
    copper = copper_images()
    for label, air in AIR.items():
        directory = RUNS / label
        directory.mkdir(exist_ok=True)
        summary, arrays = solve(
            copper, loads, .5, output_dir=directory,
            rear_trials={"open": (SINK[label], centers)}, air_trials={"open": air},
            bond_mm=20,
        )
        for row in summary:
            assert abs(row["source_W"] - row["front_W"] - row["back_W"]) < 1e-7
        path = RUNS / f"{label}.npz"
        np.savez_compressed(path, **arrays)
        print(f"Saved {path}")


if __name__ == "__main__":
    main()
