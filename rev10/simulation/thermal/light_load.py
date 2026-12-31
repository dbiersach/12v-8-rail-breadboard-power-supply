#!/usr/bin/env -S uv run python
"""Estimate REV10 temperatures with only the 15 V and 3.3 V groups loaded."""

import re
import sys
from pathlib import Path

import numpy as np
from board_model import copper_images, solve
from heat_sources import HERE, STAGES, XY, allocate_terms, read_csv, save_csv

OUT = HERE / "light_load"
LOADS = {
    "paired50": ["p15", "n15", "p3v3", "n3v3"],
    "positive50": ["p15", "p3v3"],
    "idle": [],
}


def extract(log_dir: Path) -> None:
    """Collect signed voltages and losses from all three LTspice batch logs."""
    terms = {}
    summary = []
    for case, nodes in LOADS.items():
        file_path = log_dir / f"{case}.log"
        raw = file_path.read_bytes()
        log = raw.decode(
            "utf-16" if raw.startswith(b"\xff\xfe") else "utf-8", errors="replace"
        )
        if re.search(r"fail|warning|error|not found", log, re.IGNORECASE):
            raise ValueError(f"Review LTspice messages in {file_path}")
        readings = {
            k: float(v)
            for k, v in re.findall(r"^(\w+): .*?=([-+.eE\d]+)(?=\s|$)", log, re.MULTILINE)
        }
        assert abs(readings["jackavg"] - 19) < 0.001
        voltages = {node: readings[node] for node in LOADS["paired50"]}
        assert all(
            v > 0 if node.startswith("p") else v < 0 for node, v in voltages.items()
        )
        currents = re.findall(
            r"^I(\w+) .*?252m (\w+)\)", (OUT / f"{case}.cir").read_text(), re.MULTILINE
        )
        assert len(currents) == 10 and all(
            v == ("50m" if n in nodes else "0") for n, v in currents
        )
        # Output power crosses the PCB boundary relative to TP4
        socket_power = sum(abs(voltages[n]) * 0.050 for n in nodes)
        heat = {n[5:]: v for n, v in readings.items() if n.startswith("heat_")}
        assert len(heat) == 145
        terms[case] = dict(
            heat, **{k: readings[k] for k in ["pjack", "ijack", "bias_v"]}
        )
        summary.append(
            dict(
                case=case,
                jack_V=readings["jackavg"],
                jack_A=readings["ijack"],
                jack_W=readings["pjack"],
                socket_W=socket_power,
                board_W=readings["pjack"] - socket_power,
                **voltages,
            )
        )
    save_csv(OUT / "electrical.csv", summary)
    save_csv(
        OUT / "terms.csv",
        [
            dict(
                term=k,
                unit="A"
                if "winding" in k or k == "ijack"
                else "V"
                if k == "bias_v"
                else "W",
                **{n: values[k] for n, values in terms.items()},
            )
            for k in terms["paired50"]
        ],
    )


def main() -> None:
    if len(sys.argv) > 1:
        extract(Path(sys.argv[1]).resolve())
    loads = {}
    for row in read_csv(OUT / "electrical.csv"):
        name = row["case"]
        terms = {a["term"]: float(a[name]) for a in read_csv(OUT / "terms.csv")}
        loads[name] = allocate_terms(name, terms, float(row["socket_W"]))
        assert abs(sum(loads[name].values()) - float(row["board_W"])) < 1e-8
    save_csv(
        OUT / "sources.csv",
        [
            dict(
                ref=key,
                x_mm=XY[key][0],
                y_mm=XY[key][1],
                **{
                    name + "_mW": round(1000 * heat[key], 6)
                    for name, heat in loads.items()
                },
            )
            for key in sorted(loads["paired50"], key=lambda r: -loads["paired50"][r])
        ],
    )
    # Test the assumed 97.5 mW fixed loss independently of the LTspice runs
    for name, scale in [("lower_fixed", 0.5), ("higher_fixed", 1.5)]:
        loads[name] = loads["paired50"].copy()
        for ref in STAGES:
            loads[name][ref] += 0.0975 * (scale - 1)
    mask = copper_images()
    summary, fields = solve(mask, loads, 0.5, output_dir=OUT)
    for case in ["paired50", "positive50"]:
        for face, grid in zip(["front", "back"], fields[case], strict=True):
            file_path = OUT / f"{case}_{face}_rise.csv"
            np.savetxt(file_path, grid, fmt="%.5f", delimiter=",")
            print(f"Saved {file_path}")
    for pitch, bridge in [(1.0, True), (0.5, False)]:
        summary.extend(solve(mask, loads, pitch, bridge=bridge, output_dir=OUT)[0])
    save_csv(OUT / "balance.csv", summary)


if __name__ == "__main__":
    main()
