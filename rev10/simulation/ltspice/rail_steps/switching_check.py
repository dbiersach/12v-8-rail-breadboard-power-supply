#!/usr/bin/env -S uv run python
"""Compare the Rev 10 J6 switching approximation with the averaged lead model."""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from measure_steps import average, read_traces, window, write_table
from rail_steps import CASES, HERE, RUNS

SWITCHING = HERE.parent / "switching"
sys.path.insert(0, str(SWITCHING / "resistance"))
import compare_paths

compare_paths.RUNS = RUNS / "switching"
compare_paths.fixtures.HERE = SWITCHING


def prepare(u: int, case: str, resolution: str) -> Path:
    """Use a precharged load, preserving the converter ground on the negative rail."""
    template = compare_paths.make_copy(u, "routed", resolution)
    source = template.read_text().replace(
        "../../../peak_pwm.inc", "../../../../switching/peak_pwm.inc"
    )
    template.write_text(source, encoding="ascii")
    lines = source.splitlines()
    opts = CASES[case]
    folder = RUNS / "switching" / case
    folder.mkdir(exist_ok=True)
    path = folder / template.name
    output = []
    for line in lines:
        if line.startswith("Rreturn"):
            ref = "0" if u == 2 else "g"
            line = f"Lret ret {ref} {opts.lead_nh}n Rser=10m"
        if line.startswith("Iload"):
            initial = 3.329411765 if u == 2 else -3.338461538
            output.extend(
                [
                    f"Lwire out dut {opts.lead_nh}n",
                    f"Cdut dut ret {opts.load_uf}u Rser=20m ic={initial}",
                    f"Vdemand demand 0 PWL(0 25m 3m 25m {3000 + opts.edge_us}u 500m 4m 500m {4000 + opts.edge_us}u 25m)",
                ]
            )
            line = "Bload dut ret I=V(demand)*V(dut,ret)/3.3"
        if line.startswith(".tran"):
            line = line.replace("12m 0", "5m 0")
        if line.startswith(".save"):
            line += " V(dut)"
        if line.startswith(".meas"):
            line = line.replace("8.90m TO 9m", "3.9m TO 4m").replace(
                "V(out,ret)", "V(dut,ret)"
            )
        output.append(line)
    path.write_text("\n".join(output) + "\n", encoding="ascii")
    plot = (
        template.with_suffix(".plt")
        .read_text()
        .replace("V(out,ret)", "V(dut,ret)")
        .replace("0.012)", "0.005)")
    )
    path.with_suffix(".plt").write_text(plot, encoding="ascii")
    return path


def analyze(path: Path) -> dict:
    """Measure both transitions and require recovery to the light-load mean."""
    log = path.with_suffix(".log")
    previous = log.stat().st_mtime_ns if log.exists() else None
    compare_paths.fixtures.simulate(path)
    assert previous != log.stat().st_mtime_ns
    raw = read_traces(path.with_suffix(".raw"))
    t = raw["time"] * 1000
    assert abs(t[-1] - 5) < 1e-6
    active = t >= 2.9
    v = raw["V(dut)"] - raw["V(ret)"]
    current = raw["I(Rshunt)"] * 1000
    before, high, after = [average(*window(t, v, end - 0.1, end)) for end in (3, 4, 5)]
    assert abs(before - after) < 0.001
    assert abs(average(*window(t, current, 3.9, 4)) - high * 500 / 3.3) < 0.1
    u, resolution = path.stem.split("_")
    nominal = 3.3 if u == "u2" else -3.3
    return {
        "case": path.parent.name,
        "converter": u.upper(),
        "step_ns": 10 if resolution == "base" else 5,
        "before_V": before,
        "loaded_V": high,
        "after_V": after,
        "min_V": v[active].min(),
        "max_V": v[active].max(),
        "worst_pct": 100 * np.max(abs(v[active] / nominal - 1)),
        "min_mA": current[active].min(),
        "max_mA": current[active].max(),
    }


if __name__ == "__main__":
    decks = [
        prepare(u, case, resolution)
        for case in ("base", "fast", "long_lead", "bulk", "long_slow", "short_bulk")
        for u in (2, 13)
        for resolution in ("base", "fine")
    ]
    with ThreadPoolExecutor(max_workers=4) as workers:
        write_table("switching.csv", list(workers.map(analyze, decks)))
