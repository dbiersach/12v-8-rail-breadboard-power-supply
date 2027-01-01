#!/usr/bin/env -S uv run python
"""Estimate Rev 10 board temperatures from routed copper and LTspice loss measurements."""

import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIM = HERE.parents[1] / "simulation"
sys.path.insert(0, str(SIM / "lm76003"))
sys.path.insert(0, str(SIM / "thermal"))
import board_model as board
import summarize
from rear_array import GRID, SWITCHES, collect, save_csv

import load_sweep


def heat_sources(case: str, iq: float) -> dict[str, float]:
    """Allocate the regulator, protection and output-path losses to their pads."""
    h = collect("bias", case)[1]
    amps = load_sweep.LOADS[case] / 1000
    divider = h["R112"] + h["R113"]
    h["R112"] = divider * 10100 / 85100
    h["R113"] = divider * 75000 / 85100
    draw = (h["R250"] / 47) ** 0.5 + 10 * (iq - 0.000065) + 0.0100
    for r in ("R250", "R251"):
        h[r] = 47 * draw**2
    h["U35"] = (19 - 0.38 - 5 - 94 * draw) * draw
    h["U53"] = 0.005
    h["U54"] = 1.4 * 10 * iq
    for n in (501, 512, 523, 534, 545, 556, 557, 558):
        h[f"U{n}"] = 0.00125
    for ref, v in zip(
        (20, 21, 22, 23, 51, 24, 25, 26, 27, 52),
        (0, 0, 0, 0, 0, 3.3, 5, 12, 15, 9),
        strict=True,
    ):
        h[f"U{ref}"] = (3.6 + v) * iq
    # Four strings of five optocouplers conduct while loads are enabled
    led = (19 - 0.38 - 5 * 1.2) / 2400
    h["D46"] = (draw + 4 * led) * 0.38
    # Ten 10 kΩ sense loads and 2 mA for scan logic and switching
    for r in (680, 682, 684, 686, 688, 693, 695, 697, 699, 701):
        h[f"R{r}"] = 5**2 / 10000
    h["U601"] = 0.0025
    h["U602"] = 0.0025
    h["U603"] = 0.0025
    h["U604"] = 0.0025
    for lower, upper, lo, hi, trim, resistor in [
        (117, 118, 5050, 22600, 710, 158000),
        (122, 123, 39, 174, 711, 1100),
    ]:
        h[f"R{trim}"] = 0.6**2 / resistor
        h[f"R{lower}"] = 0.6**2 / lo
        h[f"R{upper}"] = (0.6 / lo + 0.6 / resistor) ** 2 * hi
    for r in (664, 666, 669, 671):
        h[f"R{r}"] = 2400 * led**2
    with (HERE / "verification/routes.csv").open() as stream:
        resistance_map = {
            int(row["channel"]): float(row["series_mohm_20C"]) * 0.001
            for row in csv.DictReader(stream)
        }
    for j, v in enumerate((15, 12, 9, 5, 3.3)):
        for sign in (0, 1):
            u = 502 + 11 * j + 5 * sign
            q = 501 + 10 * j + 5 * sign
            for opto in (u, u + 1):
                h[f"U{opto}"] = led * 1.2
            h[f"U{u + 4}"] = (0.00075 if iq >= 0.0032 else 0.00035) * v
            h[f"U{u + 3}"] = 0.00014
            # Split the estimated distribution loss across both switch sites
            channel = [(1, 8), (2, 7), (9, 10), (3, 6), (4, 5)][j][sign]
            trace_loss = resistance_map[channel] * 1.12
            resistance = 0.085 if sign == 0 else 0.05
            switches = [q + 2, q + 3] + {4: [601, 602, 603, 604], 5: [605, 606]}.get(
                channel, []
            )
            parallel = len(switches) // 2
            for switch in switches:
                h[f"Q{switch}"] = amps**2 * (
                    resistance / parallel**2 + trace_loss / len(switches)
                )
            for resistor in (506 + 30 * j + 14 * sign, 507 + 30 * j + 14 * sign):
                h[f"R{resistor}"] = max(0.0001, (2 * v - 8.2) ** 2 / 150000)
    return h


def main() -> None:
    """Compare the same six-layer board with all sixteen sites populated and empty."""
    summarize.RUNS = load_sweep.RUNS
    board.ROOT = HERE
    board.GERBERS = HERE / "gerbers"
    board.WIDTH = 365
    board.HOLES = board.HOLES[:4] + [(359, 6), (359, 109)]
    pcb = (HERE / "rev10-protected.kicad_pcb").read_text()
    board.VIA_COUNT = pcb.count("\n\t(via\n")
    assert pcb.count("hs-pin.step") == 400 and board.VIA_COUNT > 0
    with (HERE / "verification/placement.csv").open() as f:
        sites = {row["Ref"] for row in csv.DictReader(f)}
    loads = {
        f"{case}_{m}": heat_sources(case, iq)
        for case in load_sweep.LOADS
        for m, iq in (("typ", 0.0025), ("upper", 0.0032))
    }
    assert set(next(iter(loads.values()))) <= sites
    trials = {
        "bare": (60, []),
        "sixteen60": (60, GRID),
        "sixteen100": (100, GRID),
        "sixteen30": (30, GRID),
    }
    mask = board.copper_images(HERE / "layers.pdf")
    rows, _ = board.solve(
        mask, loads, 1.0, output_dir=HERE / "work", rear_trials=trials
    )
    results = []
    for row in rows:
        assert abs(row["source_W"] - row["front_W"] - row["back_W"]) < 1e-6
        results.append(
            {
                "case": row["case"],
                "array": row["environment"],
                "heat_W": round(row["source_W"], 4),
                "front_C": round(row["front_peak_K"] + 25, 3),
                "rear_C": round(row["back_peak_K"] + 25, 3),
                "sensor_C": round(max(row[r] for r in SWITCHES) + 25, 3),
                "x_mm": row["peak_x"],
                "y_mm": row["peak_y"],
            }
        )
    save_csv(HERE / "verification/thermal.csv", results)
    save_csv(
        HERE / "verification/ambient.csv",
        [
            {
                "load_mA_each": load_sweep.LOADS[row["case"].removesuffix("_upper")],
                "array": row["array"],
                "rise_C": round(row["front_C"] - 25, 3),
                "ambient_for_45C_max_C": round(70 - row["front_C"], 3),
                "front_at_20C": round(row["front_C"] - 5, 3),
                "front_at_22C": round(row["front_C"] - 3, 3),
                "front_at_25C": row["front_C"],
            }
            for row in results
            if row["case"].endswith("_upper")
        ],
    )
    save_csv(
        HERE / "verification/pad_losses.csv",
        [
            {"ref": ref, **{k: round(load[ref], 8) for k, load in loads.items()}}
            for ref in sorted(loads["idle_typ"])
        ],
    )


if __name__ == "__main__":
    main()
