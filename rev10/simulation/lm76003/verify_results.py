#!/usr/bin/env -S uv run python
"""Cross-check rounded Rev 10 study tables without running the simulators."""

import csv
import math
import re
import sys
from pathlib import Path

from run_cases import CASES, HERE, PRIMARY, THERMAL


def records(path: Path) -> list[dict[str, str]]:
    """Read a study table."""
    with path.open(encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def check_figure(path: Path) -> None:
    """Compare the loss table to the vector coordinates in TI SNVSAK0A."""
    import pdfplumber

    with pdfplumber.open(path) as pdf:
        page = pdf.pages[31]
        curves = [
            c for c in page.curves if len(c["pts"]) == 29 and 310 < c["top"] < 325
        ]
        assert len(curves) == 3
        # Figure 32 spans 0 to 4 A and 0 to 120 percent, with y increasing downward
        source = (HERE / "loss.inc").read_text()
        for voltage, curve in zip((24, 48), curves[:2], strict=True):
            match = re.search(rf"watts{voltage}\(a\) table\(a, (.*)\)", source)
            assert match
            samples = [float(n) for n in match[1].split(",")]
            power = {}
            for x, y in curve["pts"]:
                amps = round(4 * (x - 346.7764) / 187.5821, 2)
                efficiency = 1.2 * (421.8438 - y) / 132.9842
                power[amps] = 12 * amps * (1 / efficiency - 1)
            for amps, watts in zip(samples[::2], samples[1::2], strict=True):
                assert abs(power[amps] - watts) < 0.00002
    print("Both tables match Figure 32 within 0.02 mW of digitization roundoff.")


def check_tables() -> None:
    """Check every row and recompute the two nominal BIAS losses by hand."""
    electrical = {(r["model"], r["case"]): r for r in records(HERE / "electrical.csv")}
    assert set(electrical) == {(m, c) for m, cases in CASES.items() for c in cases}
    for (model, case), r in electrical.items():
        if case == "control":
            assert float(r["max_error_pct"]) > 100 and not r["board_W"]
            continue
        assert float(r["max_error_pct"]) < 5
        assert (
            abs(float(r["jack_W"]) - float(r["socket_W"]) - float(r["board_W"])) < 2e-7
        )
        for coil in ("L3", "L11"):
            assert (
                abs(float(r[coil + "_W"]) - 0.045 * float(r[coil + "_A"]) ** 2) < 1e-7
            )
    # Adjacent 0.1 A points bracket each coil current at full load
    row = electrical["bias", "plugtyp"]
    for ic, coil, start, low, high in [
        ("U4", "L3", 0.9, (0.49307, 0.52003), (0.96166, 0.99953)),
        ("U6", "L11", 0.8, (0.46439, 0.49307), (0.92395, 0.96166)),
    ]:
        span = float(row[ic + "_span_V"])
        amps = float(row[coil + "_A"])
        fraction = (amps - start) / 0.1
        assert 0 <= fraction <= 1
        p24, p48 = [a + fraction * (b - a) for a, b in (low, high)]
        stage = p24 + (span - 24) / 24 * (p48 - p24) + 0.007 * (span - 12 / 0.94)
        assert abs(stage - 0.045 * amps**2 - float(row[ic + "_W"])) < 1e-5
    temperatures = records(HERE / "temperatures.csv")
    keys = {(r["model"], r["case"], r["cooling"]) for r in temperatures}
    assert len(keys) == len(temperatures) == 3 * (len(electrical) - 1)
    for r in temperatures:
        watts = float(electrical[r["model"], r["case"]]["board_W"])
        assert abs(watts - float(r["front_W"]) - float(r["rear_W"])) < 0.000011
        assert float(r["front_C"]) >= float(r["hottest_sensor_pad_C"])
    for case in PRIMARY:
        folder = THERMAL if case in ("loss", "plugtyp") else THERMAL / "light_load"
        ref = next(
            r
            for r in records(folder / "balance.csv")
            if r["case"] == case
            and r["environment"] == "open"
            and r["pitch_mm"] == "0.5"
            and r["spreading"] == "strips"
        )
        row = next(
            r
            for r in temperatures
            if r["model"] == "reference"
            and r["case"] == case
            and r["cooling"] == "open"
        )
        assert math.isclose(
            float(ref["front_peak_K"]) + 25, float(row["front_C"]), abs_tol=0.001
        )
    cooling = records(HERE / "cooling.csv")
    assert len({(r["case"], r["trial"]) for r in cooling}) == len(cooling) == 36
    for r in cooling:
        model, case = r["case"].split("_")
        assert (
            abs(float(r["board_W"]) - float(electrical[model, case]["board_W"]))
            < 0.000006
        )
    print(
        f"Checked {len(electrical)} electrical, {len(temperatures)} surface and {len(cooling)} cooling rows."
    )


if __name__ == "__main__":
    check_tables()
    if len(sys.argv) > 1:
        check_figure(Path(sys.argv[1]).resolve())
