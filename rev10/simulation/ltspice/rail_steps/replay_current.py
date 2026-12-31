#!/usr/bin/env -S uv run python
"""Replay simulated signed shunt currents into the Rev 10 overload model."""

import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from measure_steps import CHANNELS, read_traces, window, write_table
from rail_steps import CASES, HERE, RUNS

RANGES = {50: 2, 100: 3, 500: 4}


def prepare(name: str) -> Path:
    """Keep each load edge and compress the quiet intervals between edges."""
    case = "base" if name == "overload" else name.removesuffix("_slew")
    folder = RUNS / case
    log = (folder / f"{case}.log").read_text()
    if "Total elapsed time" not in log or re.search(
        "fail|warning|error:", log, re.IGNORECASE
    ):
        raise ValueError(f"Complete the rail simulation for {case} first")
    raw = read_traces(folder / f"{case}.raw")
    t = raw["time"] * 1000 + 250
    folder = RUNS / name / "replay"
    folder.mkdir(parents=True, exist_ok=True)
    rated = CASES[case].load_ma
    selection = RANGES.get(rated, 4)
    source = (HERE.parent / "trip.cir").read_text(encoding="ascii")
    lines = ["* Rev 10 current replay / " + name, f".param sel={selection}"]
    for line in source.splitlines():
        if line.startswith("Bselected"):
            break
        if line.startswith(("*", ".step", ".meas", "Vclock", "Vhold", "Vdemand")):
            continue
        if name.endswith("_slew") and line.startswith("Rdelay"):
            # Limit the current into 5.305 nF to model 0.4 V/us
            resistor, a, b, _ = line.split()
            line = f"B{resistor} {a} {b} I=limit(V({a},{b})/1k,-2.122m,2.122m)"
        if line.startswith("Bload"):
            n = int(line.split()[0][5:])
            y = raw[f"I(R{199 + n})"]
            chunks = []
            for i, edge in enumerate((255, 257, 268, 271)):
                times, amps = window(t, y, edge - 0.04, edge + 0.12)
                local = (times - edge + 0.04) * 0.001 + 0.0002 * i
                unique = np.r_[np.diff(local) > 1e-14, True]
                chunks.append(np.column_stack((local[unique], amps[unique])))
            data = np.concatenate(chunks)
            data[0, 0] = 0
            if name == "overload" and n == 1:
                data[:, 1] = 0.60
            path = folder / f"r{199 + n}.txt"
            np.savetxt(path, data, fmt="%.13g")
            line = f"Itest{n} j{n} 0 PWL FILE={path.name}"
        lines.append(line)
    lines.extend(
        [
            "Vhold press 0 0",
            "Vclock clear 0 0",
            ".temp 27",
            ".options method=gear threads=1 plotwinsize=0 numdgt=15",
            ".tran 0 760u 0 20n uic",
            ".save V(trip) V(ref) V(vzero)",
        ]
    )
    for n in range(1, 11):
        node = "protected" if n in (5, 6, 7, 8, 10) else "filtered"
        lines.append(f".save V({node}{n}) V(q{n})")
    lines.append(".end")
    path = folder / "replay.cir"
    path.write_text("\n".join(lines) + "\n", encoding="ascii")
    path.with_suffix(".plt").write_bytes((HERE / "replay.plt").read_bytes())
    return path


def replay(name: str) -> list[dict]:
    """Measure maximum comparator input and check which memories set."""
    path = prepare(name)
    raw_path = path.with_suffix(".raw")
    before = raw_path.stat().st_mtime_ns if raw_path.exists() else None
    subprocess.run(
        [str(Path(sys.argv[1]).resolve()), "-b", path.name],
        cwd=path.parent,
        creationflags=subprocess.CREATE_NO_WINDOW,
        check=True,
        timeout=180,
    )
    text = path.with_suffix(".log").read_text(errors="replace")
    if (
        raw_path.stat().st_mtime_ns == before
        or "Total elapsed time" not in text
        or re.search("fail|warning|error:|tolerance relaxed", text, re.IGNORECASE)
    ):
        raise ValueError(f"Review {path}")
    raw = read_traces(raw_path)
    rows = []
    for n in range(1, 11):
        shunt = f"R{199 + n}"
        pin = next(r["socket"] for r in CHANNELS if r["shunt"] == shunt)
        node = "protected" if n in (5, 6, 7, 8, 10) else "filtered"
        sense = raw[f"V({node}{n})"]
        # The first UIC sample precedes establishment of the reference
        valid = raw["time"] > 1e-6
        margin = raw["V(ref)"][valid] - sense[valid]
        crossings = np.flatnonzero(raw[f"V(q{n})"] > 2.5)
        latched = int(bool(len(crossings)))
        first_us = raw["time"][crossings[0]] * 1e6 if latched else None
        rows.append(
            {
                "case": name,
                "pin": pin,
                "shunt": shunt,
                "threshold_V": raw["V(ref)"][-1],
                "peak_V": sense.max(),
                "margin_mV": margin.min() * 1000,
                "latched": latched,
                "first_us": first_us,
            }
        )
    if name == "overload":
        assert rows[0]["latched"] and max(raw["V(trip)"]) > 2.5
    print(name, sum(row["latched"] for row in rows), "memories set", flush=True)
    return rows


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as workers:
        groups = workers.map(
            replay, ["overload", *CASES, *(name + "_slew" for name in CASES)]
        )
        write_table("protection.csv", [row for group in groups for row in group])
