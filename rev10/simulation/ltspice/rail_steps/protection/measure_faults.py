#!/usr/bin/env -S uv run python
"""Measure the coupled Rev 10 simulations and calculate independent DC thresholds."""

import csv
import re
import sys
from itertools import product

import numpy as np

from startup_faults import CASES, HERE, RUNS, rails

sys.path.insert(0, str(HERE.parents[1] / "switching"))
from measure_switching import read_traces

with (HERE.parents[3] / "verification/channels.csv").open() as stream:
    CHANNELS = {r["shunt"]: r for r in csv.DictReader(stream)}


def write_table(filename: str, rows: list[dict]) -> None:
    """Save compact tables without rounding intermediate calculations."""
    path = HERE / filename
    with path.open("w", newline="", encoding="ascii") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    k: round(float(v), 6) if isinstance(v, (float, np.floating)) else v
                    for k, v in row.items()
                }
            )
    print(f"Saved {path}")


def threshold(tap: int, signs: tuple[int, ...]) -> float:
    """Calculate the static rising current in mA with finite selected contact resistance."""
    aux = 5 + 0.15 * signs[0]
    rtop = 40200 * (1 + 0.01 * signs[1])
    rbottom = 10000 * (1 + 0.01 * signs[2])
    zero = aux * rbottom / (rtop + rbottom)
    r = [
        v * (1 + 0.01 * s)
        for v, s in zip((510, 510, 1000, 8200, 4870), signs[3:8], strict=True)
    ]
    lower, upper = sum(r[:tap]), sum(r[tap:])
    pull = 1e6 * (1 + 0.01 * signs[8])
    delta = (aux - zero) * lower / (lower + upper)
    delta *= pull / (pull + 0.1 + lower * upper / (lower + upper))
    gain = 100 * (1 + 0.005 * signs[9])
    shunt = 0.05 * (1 + 0.01 * signs[10])
    return 1000 * ((delta - 0.0025 * signs[11]) / gain - 60e-6 * signs[12]) / shunt


def dc_limits() -> None:
    """Enumerate independent resistor, reference, amplifier and comparator endpoints."""
    rows = []
    for tap, setting in enumerate((25, 50, 100, 500), 1):
        values = [threshold(tap, s) for s in product((-1, 1), repeat=13)]
        rows.append(
            {
                "setting_mA": setting,
                "corners": len(values),
                "min_mA": min(values),
                "nominal_mA": threshold(tap, (0,) * 13),
                "max_mA": max(values),
            }
        )
    write_table("thresholds.csv", rows)


def measure(name: str) -> tuple[dict, list[dict]]:
    """Extract signed rail peaks, the first trip and the onset of converter inhibition."""
    case = CASES[name]
    stem = RUNS / name / name
    log = stem.with_suffix(".log").read_text(errors="replace")
    assert "Total elapsed time" in log and not re.search(
        "failed|warning|error:|timestep too small|tolerance relaxed", log, re.IGNORECASE
    ), name
    raw = read_traces(stem.with_suffix(".raw"))
    t = raw["time"] * 1000 + 180
    load = 331 if case.series else 251
    event = load + 3
    assert abs(t[0] - 180) < 1e-6 and abs(t[-1] - load - 13) < 1e-6
    start = t.searchsorted(load)
    fault = t.searchsorted(event)
    stop = t.searchsorted(load + 7)
    trip = np.flatnonzero(raw["V(trip)"] >= 2.5)
    cut = np.flatnonzero(raw["V(inhibit)"] >= 2.5)
    assert bool(trip.size) == bool(cut.size)
    idx = trip[0] if trip.size else len(t)
    first = ""
    if trip.size:
        # Both the input shutdown and the converter inhibit must stay asserted
        assert raw["V(trip)"][idx:].min() > 2.45 and raw["I(Blim)"][-1] < 1e-5
        assert raw["V(inhibit)"][cut[0] :].min() >= 2.5
        idx_channel = np.argmax([raw[f"V(setoc{i + 1})"][idx] for i in range(10)])
        first = CHANNELS[f"R{200 + idx_channel}"]["socket"]
    rows = []
    for i, rail in enumerate(rails.RAILS):
        shunt = f"R{200 + i}"
        info = CHANNELS[shunt]
        nominal = float(info["V"][:-1])
        v = raw[f"V(dut_{rail})"] - raw[f"V(ret{rail[1:]})"]
        current = raw[f"I({shunt})"] * 1000
        margin = raw[f"V(m{i + 1})"] * 1000
        error = abs(v / nominal - 1) * 100
        before = min(idx + 1, start)
        during = slice(start, min(fault, idx + 1))
        peak = np.argmax(current[:before] * np.sign(nominal))
        opposite = np.argmax(-v[:before] * np.sign(nominal))
        rows.append(
            {
                "case": name,
                "pin": info["socket"],
                "shunt": shunt,
                "nominal_V": nominal,
                "opposite_peak_V": v[opposite] if v[opposite] * nominal < 0 else 0,
                "start_peak_mA": current[peak],
                "start_peak_ms": t[peak],
                "start_margin_mV": margin[:before].min(),
                "pre_load_V": v[start - 1],
                "step_margin_mV": margin[during].min() if idx >= start else "",
                "step_error_pct": error[during].max() if idx >= start else "",
                "pre_fault_V": v[fault - 1] if idx >= fault else "",
                "event_min_V": v[fault:stop].min() if idx >= fault else "",
                "event_max_V": v[fault:stop].max() if idx >= fault else "",
                "event_min_mA": current[fault:stop].min() if idx >= fault else "",
                "event_max_mA": current[fault:stop].max() if idx >= fault else "",
                "end_V": v[-1],
            }
        )
    after = bool(trip.size and idx >= fault)
    pre = abs(raw["V(ref)"][start - 1] - raw["V(vzero)"][start - 1])
    equivalent = (
        1000
        * (
            (pre - case.bias * 0.0025) / (100 * (1 + 0.005 * case.bias))
            - 60e-6 * case.bias
        )
        / (0.05 * (1 + 0.01 * case.bias))
    )
    if not case.bias:
        tap = (25, 50, 100, 500).index(case.setting) + 1
        actual_bias = raw["V(aux5)"][start - 1] - raw["V(gin)"][start - 1]
        assert abs(equivalent - threshold(tap, (0,) * 13) * actual_bias / 5) < 0.01
    fault_current = raw.get("I(Bfault)")
    if case.event == "discharge":
        # Check current conservation at the remote positive load
        balance = raw["I(R200)"] - raw["I(Cp15)"] - fault_current
        balance -= 0.025 * (raw["V(dut_p15)"] - raw["V(ret15)"]) / 15
        assert max(abs(balance[fault:stop])) < 0.002
    if not trip.size and case.event == "normal":
        for row in rows:
            if case.pair:
                continue
            predicted = case.demand * row["pre_fault_V"] / abs(row["nominal_V"])
            assert abs(predicted - row["event_min_mA"]) < 0.1
    phase = "none"
    if trip.size:
        if idx < start:
            phase = "startup"
        elif idx < fault:
            phase = "load"
        elif idx < stop:
            phase = "event"
        else:
            phase = "release"
    summary = {
        "case": name,
        "setting_mA": case.setting,
        "demand_mA": case.demand,
        "cap_uF": case.uf,
        "precharge_ohm": case.series,
        "trip_phase": phase,
        "first_pin": first,
        "trip_ms": t[idx] if trip.size else "",
        "trip_from_event_us": (t[idx] - event) * 1000 if after else "",
        "inhibit_from_trip_us": (t[cut[0]] - t[idx]) * 1000 if trip.size else "",
        "crossing_mA": equivalent,
        "peak_U12_A": raw["I(Blim)"].max(),
        "step_U12_A": raw["I(Blim)"][during].max() if idx >= start else "",
        "startup_margin_mV": min(r["start_margin_mV"] for r in rows),
        "step_margin_mV": min(r["step_margin_mV"] for r in rows),
        "step_error_pct": max(r["step_error_pct"] for r in rows),
        "fault_peak_A": fault_current[fault:stop].max()
        if fault_current is not None
        else "",
        "cap_discharge_A": -raw["I(Cp15)"][fault:stop].min()
        if case.event == "discharge"
        else "",
        "remote_neg_min_V": rows[4]["event_min_V"]
        if case.event == "return_open"
        else "",
        "remote_pos_min_V": rows[3]["event_min_V"]
        if case.event == "return_open"
        else "",
    }
    return summary, rows


if __name__ == "__main__":
    dc_limits()
    summary, details = [], []
    for name in CASES:
        item, channels = measure(name)
        summary.append(item)
        details.extend(channels)
    write_table("cases.csv", summary)
    write_table("rails.csv", details)
