#!/usr/bin/env -S uv run python
"""Measure Rev 10 load steps and project the low-line plateau to thermal equilibrium."""

import csv
import re
import sys

import numpy as np

from rail_steps import CASES, HERE, RAILS, RUNS, SIMULATION

sys.path.insert(0, str(HERE.parent / "switching"))
sys.path.insert(0, str(SIMULATION / "thermal"))
from board_model import copper_images, solve
from heat_sources import CHANNELS, SWITCHES, allocate_terms
from measure_switching import average, read_traces


def mean(t: np.ndarray, y: np.ndarray, end: float) -> float:
    """Average the final 500 µs before an event at end milliseconds."""
    return float(average(*window(t, y, end - 0.5, end)))


def window(
    t: np.ndarray, y: np.ndarray, start: float, end: float
) -> tuple[np.ndarray, np.ndarray]:
    """Interpolate both endpoints so adaptive samples cover the exact interval."""
    s = slice(t.searchsorted(start, "right"), t.searchsorted(end))
    return np.r_[start, t[s], end], np.r_[
        np.interp(start, t, y), y[s], np.interp(end, t, y)
    ]


def measure(
    name: str, rails: list[dict], events: list[dict], power: list[dict]
) -> dict[str, float]:
    """Check saved measurements and return watts by component for the thermal solver."""
    stem = RUNS / name / name
    log = stem.with_suffix(".log").read_text()
    assert "Total elapsed time" in log and not re.search(
        "fail|warning|error:|tolerance relaxed", log, re.IGNORECASE
    )
    values = {
        k: float(v)
        for k, v in re.findall(
            r"^(\w+): .*?=([-+.eE\d]+) FROM 0.014 TO 0.015", log, re.MULTILINE
        )
    }
    terms = {k.removeprefix("heat_"): v for k, v in values.items()}
    assert len(terms) == 148
    raw = read_traces(stem.with_suffix(".raw"))
    t = raw["time"] * 1000 + 250
    assert abs(t[0] - 250) < 1e-6 and abs(t[-1] - 275) < 1e-6
    active = (t >= 254) & (t <= 274)
    jack = raw["V(jack)"] - raw["V(gin)"]
    bus = raw["V(bus)"]
    output = 0.0
    for index, rail in enumerate(RAILS):
        shunt = f"R{200 + index}"
        channel = next(row for row in CHANNELS if row["shunt"] == shunt)
        nominal = float(channel["V"][:-1])
        sign = np.sign(nominal)
        pair = rail[1:]
        assert nominal == float(pair.replace("v", ".")) * (
            1 if rail.startswith("p") else -1
        )
        node = rail + ("_out" if pair == "3v3" else "v_out")
        voltage = raw[f"V(dut_{rail})"] - raw[f"V(ret{pair})"]
        current = raw[f"I({shunt})"]
        output += average(*window(t, raw[f"V({node})"] * current, 264, 265))
        high = mean(t, voltage, 265)
        amp = mean(t, current, 265)
        expected = sign * CASES[name].load_ma
        if not CASES[name].current_sink:
            expected *= high / nominal
        assert abs(1000 * amp - expected) < 0.1
        err = abs(voltage / nominal - 1) * 100
        peak = np.flatnonzero(active)[np.argmax(err[active])]
        info = {
            "case": name,
            "pin": channel["socket"],
            "rail_V": nominal,
            "shunt": shunt,
        }
        rails.append(
            dict(
                **info,
                before_V=mean(t, voltage, 255),
                loaded_V=mean(t, voltage, 260),
                low_line_V=high,
                low_line_mA=amp * 1000,
                after_V=mean(t, voltage, 274),
                min_V=voltage[active].min(),
                max_V=voltage[active].max(),
                min_mA=current[active].min() * 1000,
                max_mA=current[active].max() * 1000,
                worst_pct=err[peak],
                at_ms=t[peak],
            )
        )
        for start, end in [
            (255, 257),
            (257, 260),
            (260, 265),
            (265, 268),
            (268, 271),
            (271, 274),
        ]:
            times, v = window(t, voltage, start, end)
            _, ma = window(t, current * 1000, start, end)
            target = mean(t, voltage, end)
            delta = target - mean(t, voltage, start)
            outside = np.flatnonzero(abs(v - target) > abs(nominal) * 0.005)
            recovery = 0.0
            if len(outside):
                first_inside = outside[-1] + 1
                recovery = None
                if first_inside < len(times):
                    recovery = (times[first_inside] - start) * 1000
            events.append(
                dict(
                    **info,
                    edge_ms=start,
                    delta_mV=1000 * delta,
                    final_V=target,
                    min_V=v.min(),
                    max_V=v.max(),
                    min_mA=ma.min(),
                    max_mA=ma.max(),
                    settle_0p5pct_us=recovery,
                )
            )
    heat = allocate_terms(name, terms, output)
    power.append(
        {
            "case": name,
            "jack_V": mean(t, jack, 265),
            "min_jack_V": jack[active].min(),
            "min_bus_V": bus[active].min(),
            "peak_U12_A": raw["I(Blim)"][active].max(),
            "jack_W": terms["pjack"],
            "output_W": output,
            "board_W": sum(heat.values()),
            "U4_W": heat["U4"],
            "U6_W": heat["U6"],
        }
    )
    return heat


def write_table(filename: str, rows: list[dict]) -> None:
    """Keep signed quantities and round only after all checks."""
    file_path = HERE / filename
    with file_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    k: round(float(v), 6) if isinstance(v, (float, np.floating)) else v
                    for k, v in row.items()
                }
            )
    print(f"Saved {file_path}")


def main() -> None:
    """Apply the same six-layer model to each independent steady low-line load."""
    rails, events, power = [], [], []
    loads = {name: measure(name, rails, events, power) for name in CASES}
    write_table("rails.csv", rails)
    write_table("events.csv", events)
    write_table("power.csv", power)
    summary, _ = solve(copper_images(), loads, 0.5, output_dir=RUNS)
    surfaces = []
    for row in summary:
        assert abs(row["source_W"] - row["front_W"] - row["back_W"]) < 1e-7
        surfaces.append(
            {
                "case": row["case"],
                "air": row["environment"],
                "front_W": row["front_W"],
                "back_W": row["back_W"],
                "front_C": 25 + row["front_peak_K"],
                "back_C": 25 + row["back_peak_K"],
                "sensor_C": 25 + max(row[s] for s in SWITCHES),
                "x_mm": row["peak_x"],
                "y_mm": row["peak_y"],
            }
        )
    write_table("thermal.csv", surfaces)


if __name__ == "__main__":
    main()
