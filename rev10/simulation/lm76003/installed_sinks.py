#!/usr/bin/env -S uv run python
"""Estimate board temperatures with the 16 bonded XSD188-541 parts on Rev 10."""

from summarize import HERE, RUNS, SWITCHES, collect, copper_images, read_csv, save_csv, solve


def main() -> None:
    """Use the installed positions, front-side coordinates and the six copper layers."""
    positions = read_csv(HERE.parents[1] / "mechanical" / "heatsink-positions.csv")
    centers = [
        (float(row["Front_X_from_left_mm"]), float(row["Front_Y_from_bottom_mm"]))
        for row in positions
    ]
    assert len(set(centers)) == len(positions) == 16
    assert all(row["MPN"] == "XSD188-541" for row in positions)
    loads = {
        f"{model}_{case}": collect(model, case)[1]
        for model in ("curve", "bias")
        for case in ("idle", "paired50", "positive50", "plugtyp", "loss")
    }
    # Effective bond-to-air resistance includes the downward-facing fins
    sinks = {"open": (37.67306, centers), "weak": (60, centers), "guard": (80, centers)}
    air = {"open": (8, 8), "weak": (8, 8), "guard": (5, 6)}
    rows, _ = solve(
        copper_images(), loads, 0.5, output_dir=RUNS,
        rear_trials=sinks, air_trials=air, bond_mm=20,
    )
    results = []
    for row in rows:
        for ambient in (25, 30):
            results.append(
                dict(
                    load=row["case"],
                    environment=row["environment"],
                    ambient_C=ambient,
                    each_K_W=sinks[row["environment"]][0],
                    board_W=round(row["source_W"], 5),
                    front_C=round(row["front_peak_K"] + ambient, 3),
                    rear_C=round(row["back_peak_K"] + ambient, 3),
                    hottest_sensor_pad_C=round(max(row[s] for s in SWITCHES) + ambient, 3),
                    peak_x_mm=row["peak_x"],
                    peak_y_mm=row["peak_y"],
                    balance_error_W=abs(row["source_W"] - row["front_W"] - row["back_W"]),
                )
            )
    save_csv(HERE / "installed_sinks.csv", results)


if __name__ == "__main__":
    main()
