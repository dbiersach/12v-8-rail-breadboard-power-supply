#!/usr/bin/env -S uv run python
"""Measure the simulated protection response at the remote jacks and check trip limits."""

import csv
import re
import sys
from itertools import product
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "protection"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from measure_faults import read_traces
from protected_outputs import HERE, RUNS, TESTS, source


def save(name: str, rows: list[dict]) -> None:
    """Save compact tables beside the simulation generator."""
    path = HERE / name
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path}")


def crossing(
    tap: int, s: tuple[int, ...], ladder_ohms: tuple[int, ...] = (510, 510, 1000, 8200, 330)
) -> float:
    """Solve the 3.3 V reference ladder with 13 independent error contributions."""
    top = 3.3 * (1 + s[0] * 0.002)
    zero = top / (1 + 5.6 * (1 + s[1] * 0.001) / (1 + s[2] * 0.001))
    ladder = [
        v * (1 + k * 0.001)
        for k, v in zip(s[3:8], ladder_ohms, strict=True)
    ]
    lo = sum(ladder[:tap])
    hi = sum(ladder[tap:])
    pull = 1e6 * (1 + 0.001 * s[8])
    ref = (top - zero) * lo / (lo + hi) * pull / (pull + 0.1 + lo * hi / (lo + hi))
    return (
        ((ref - 0.0025 * s[9]) / (100 * (1 + 0.00015 * s[10])) - s[11] * 10e-6)
        * 1000
        / (0.05 * (1 + s[12] * 0.01))
    )


def measure(name: str) -> dict:
    """Report all-rail error across the load step, and signed J6 peaks during the fault."""
    path = RUNS / name / name
    log = path.with_suffix(".log").read_text()
    assert "Total elapsed time" in log and not re.search(
        "failed|warning|error:|tolerance relaxed", log, re.IGNORECASE
    )
    a = read_traces(path.with_suffix(".raw"))
    ms = a["time"] * 1000 + 180
    assert abs(ms[-1] - 344) < 0.00001

    def first(node: str) -> float | None:
        indices = np.flatnonzero(a[f"V({node})"] > 2.5)
        return float(ms[indices[0]]) if indices.size else None

    run = first("run")
    trip = first("trip")
    assert (run is None) == (name == "open_charge")
    step = (ms >= 331) & (ms < 334)
    event = (ms >= 334) & (ms <= 338)
    line = (ms >= 340) & (ms < 344)
    high = 0
    line_error = 0
    ramp_margin = None
    if run:
        ramp = (ms >= run) & (ms < 331)
        ramp_margin = min(a[f"V(m{n})"][ramp].min() for n in range(1, 11)) * 1000
    for rail in source.rails.RAILS:
        pair = rail[1:]
        nominal = float(pair.replace("v", ".")) * (1 if rail[0] == "p" else -1)
        v = a[f"V(jack_{rail})"] - a[f"V(ret{pair})"]
        line_error = max(line_error, max(abs(v[line] / nominal - 1)) * 100)
        high = max(high, max(abs(v[step] / nominal - 1)) * 100)
    margin = min(a[f"V(m{n})"][step].min() for n in range(1, 11)) * 1000
    vp = a["V(jack_p3v3)"] - a["V(ret3v3)"]
    vn = a["V(jack_n3v3)"] - a["V(ret3v3)"]
    startup_trip = trip is not None and trip < 331
    if startup_trip:
        assert name.startswith(("leak", "slow"))
    if trip:
        assert (
            (startup_trip or trip >= 334)
            and a["V(run)"][-1] < 0.1
            and a["V(trip)"][-1] > 2.5
        )
    if name.startswith("nom") or name in {"slew25", "slew500", "design25", "design500"}:
        assert trip is None and high < 5
    if name.startswith("return") or name in {"slew_open", "design_open"}:
        assert trip and first("watch") and vn[event].min() > -3.465
    joules = None
    if "I(Lmotor)" in a and TESTS[name].event != "stall":
        if "I(Bdump)" in a:
            p = a["I(Bdump)"] * vp
        else:
            p = a["I(Bdump4)"] * vp - a["I(Bdump5)"] * vn
        joules = np.sum((p[1:] + p[:-1]) * 0.5 * np.diff(ms) * 0.001)
    vspan = a["V(sense_supply)"] - a["V(dut_n15)"]
    if startup_trip:
        interval = (ms >= run) & (ms <= trip)
        ramp_margin = min(a[f"V(m{n})"][interval].min() for n in range(1, 11)) * 1000
    row = {
        "deck": name,
        "setting_mA": TESTS[name].ma,
        "on_ms": run,
        "ramp_margin_mV": ramp_margin,
        "line_error_pct": line_error if run and not trip else None,
        "margin_mV": margin if run and not startup_trip else None,
        "all_rail_step_error_pct": high if run and not startup_trip else None,
        "startup_trip_ms": trip if startup_trip else None,
        "trip_after_event_us": (trip - 334) * 1000
        if trip and not startup_trip
        else None,
        "J6_pos_min_V": min(vp[event]),
        "J6_pos_max_V": max(vp[event]),
        "J6_neg_min_V": min(vn[event]),
        "J6_shunt_min_A": min(a["I(R203)"][event]),
        "J6_shunt_max_A": max(a["I(R203)"][event]),
        "peak_motor_abs_A": max(abs(a["I(Lmotor)"])) if "I(Lmotor)" in a else None,
        "dump_mJ": joules * 1000 if joules is not None else None,
        "max_supply_to_remote_n15_V": max(vspan),
    }
    return {
        k: round(float(v), 6) if isinstance(v, float) else v for k, v in row.items()
    }


if __name__ == "__main__":
    results = []
    for tap, ma in enumerate((25, 50, 100, 500), 1):
        values = [crossing(tap, s) for s in product((-1, 1), repeat=13)]
        results.append(
            {
                "setting_mA": ma,
                "min_mA": round(min(values), 4),
                "nominal_mA": round(crossing(tap, (0,) * 13), 4),
                "max_mA": round(max(values), 4),
            }
        )
    save("thresholds.csv", results)
    save("results.csv", [measure(name) for name in TESTS])
