#!/usr/bin/env -S uv run python
"""Extract the first 30 V gap crossing and J6.3 output stress without assuming breakdown."""

import csv
import re
import sys
from pathlib import Path

import numpy as np
from inductive_loads import HERE, RUNS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "protection"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from measure_faults import read_traces


def measure(name: str) -> dict:
    """Use the interruption window for the coil and 3 ms of reverse demand for the driver."""
    stem = RUNS / name / name
    log = stem.with_suffix(".log").read_text()
    assert "Total elapsed time" in log and not re.search(
        "failed|warning|error:|tolerance relaxed", log, re.IGNORECASE
    )
    raw = read_traces(stem.with_suffix(".raw"))
    t = raw["time"]
    stall = name == "stall"
    time = t - (0.074 if stall else 0.003)
    window = time >= 0
    voltage = (
        raw["V(dut_p3v3)"] - raw["V(ret3v3)"]
        if stall
        else raw["V(dut)"] - raw["V(ret)"]
    )
    current = raw["I(R203)" if stall else "I(Rshunt)"]
    out = {
        "case": name,
        "load_min_V": voltage[window].min(),
        "load_max_V": voltage[window].max(),
        "shunt_min_A": current[window].min(),
        "shunt_max_A": current[window].max(),
        "bus_end_V": raw["V(bus)"][-1],
        "gap_30V_ns": "",
        "coil_min_V_if_bounded": "",
        "trip_us": "",
        "peak_motor_A": "",
    }
    if "V(coil)" in raw:
        gap = raw["V(dut)"] - raw["V(coil)"]
        above = np.flatnonzero(window & (gap >= 30))
        if above.size:
            n = above[0]
            out["gap_30V_ns"] = (
                np.interp(30, gap[n - 1 : n + 1], time[n - 1 : n + 1]) * 1e9
            )
        else:
            out["coil_min_V_if_bounded"] = (raw["V(coil)"] - raw["V(ret)"])[
                window
            ].min()
    if stall:
        out["trip_us"] = time[np.flatnonzero(raw["V(trip)"] >= 2.5)[0]] * 1e6
        out["peak_motor_A"] = raw["I(Lmotor)"].max()
    return {
        k: round(float(v), 6) if isinstance(v, float) else v for k, v in out.items()
    }


if __name__ == "__main__":
    rows = [
        measure(n)
        for n in (
            "gap",
            "gap_fine",
            "gap_1nf",
            "socket_diode",
            "coil_diode",
            "coil_cap",
            "regen",
            "regen_load",
            "stall",
        )
    ]
    path = HERE / "results.csv"
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path}")
