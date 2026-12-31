#!/usr/bin/env -S uv run python
"""Compare hypothetical underside thermal paths using Rev 10 copper and loads."""

from summarize import HERE, RUNS, SWITCHES, collect, copper_images, save_csv, solve

# Centers in mm as seen through the board from the component side
PAIR = [(87, 22), (42, 22)]
REV9 = [(19, 90.5), (42, 101.5), (87, 68), (42, 68)]
TRIALS = {
    "rev9_60": (60, REV9),
    "pair_60": (60, PAIR),
    "six_60": (60, REV9 + PAIR),
    "six_30": (30, REV9 + PAIR),
}


def main() -> None:
    """Compare locations at the same 8 W/(m² K) air film and 25 °C ambient."""
    loads = {
        f"{model}_{case}": collect(model, case)[1]
        for model in ("reference", "curve", "bias")
        for case in ("plugtyp", "idle", "paired50")
    }
    rows, _ = solve(copper_images(), loads, 0.5, output_dir=RUNS, rear_trials=TRIALS)
    results = []
    for row in rows:
        results.append(
            {
                "case": row["case"],
                "trial": row["environment"],
                "board_W": round(row["source_W"], 5),
                "front_C": round(row["front_peak_K"] + 25, 4),
                "rear_C": round(row["back_peak_K"] + 25, 4),
                "x_mm": row["peak_x"],
                "y_mm": row["peak_y"],
                "hottest_sensor_pad_C": round(max(row[s] for s in SWITCHES) + 25, 4),
            }
        )
    save_csv(HERE / "cooling.csv", results)


if __name__ == "__main__":
    main()
