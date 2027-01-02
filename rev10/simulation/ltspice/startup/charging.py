#!/usr/bin/env -S uv run python
"""Estimate forward overload requests when Rev 10 charges external capacitors."""

import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from start_loads import HERE, RUNS, startup

RAILS = ("p15", "p12", "p5", "p3v3", "n3v3", "n5", "n12", "n15", "p9", "n9")
WINDOW = "FROM 180m TO 275m"


def make_case(template: str, selected: str, uf: float, ma: int, step: str) -> Path:
    """Copy the ten-rail deck and add a 30 kHz monitor to each loaded branch."""
    deck = template.split(".end")[0].replace("275m 0 1u uic", f"275m 0 {step} uic")
    deck += "\n* Each branch uses its socket center for the return\n"
    for index, rail in enumerate(RAILS):
        if selected not in (rail, "all"):
            continue
        pins = re.search(rf"^Bload{rail} (\w+) (\w+) ", template, re.MULTILINE)
        assert pins
        a, b = pins.groups()
        shunt = f"R{200 + index}"
        sign = -1 if rail.startswith("n") else 1
        deck += f"""
Cext{rail} {a} {b} {uf}u Rser=20m
Bfixture{rail} {a} {b} I={ma}m*tanh(V({a},{b})/0.5)
Bamp{rail} amp{rail} 0 V=limit(.996016+{5*sign}*I({shunt}),0,4.95)
Rdelay{rail} amp{rail} filtered{rail} 1k
Cdelay{rail} filtered{rail} 0 5.305n IC=.996016
.save V(filtered{rail}) I({shunt})
.meas tran peak_{rail} MAX ({sign}*I({shunt})) {WINDOW}
.meas tran amp_{rail} MAX V(filtered{rail}) {WINDOW}
.meas tran over_{rail} INTEG (if(V(filtered{rail})>1.1315,1,0)) {WINDOW}
"""
    label = f"charge_{selected}_{uf}u_{ma}m_{step}".replace(".", "r")
    path = RUNS / f"{label}.cir"
    path.write_text(deck + ".end\n", encoding="ascii")
    return path


def measure(path: Path) -> list[dict]:
    """Reject stale logs and report time above the nominal 25 mA range threshold."""
    log = path.with_suffix(".log")
    if sys.argv[1] != "tables":
        before = log.stat().st_mtime_ns if log.exists() else None
        subprocess.run(
            [str(Path(sys.argv[1]).resolve(strict=True)), "-b", path.name],
            cwd=RUNS, check=True, timeout=300, creationflags=subprocess.CREATE_NO_WINDOW,
        )
        if log.stat().st_mtime_ns == before:
            raise RuntimeError(f"Stale log {log}")
    text = log.read_text(encoding="latin1")
    if "Total elapsed time" not in text or re.search("warning|fail|error", text, re.I):
        raise RuntimeError(f"Review {log}")
    values = dict(re.findall(r"^(\w+): .*?=([-+.eE\d]+) FROM", text, re.M))
    rows = []
    for rail in RAILS:
        if f"over_{rail}" not in values:
            continue
        rows.append(dict(
            deck=path.name,
            rail=rail.replace("p", "+").replace("n", "-").replace("v", "."),
            peak_mA=round(1000 * float(values[f"peak_{rail}"]), 4),
            monitor_V=round(float(values[f"amp_{rail}"]), 6),
            above_threshold_us=round(1e6 * float(values[f"over_{rail}"]), 3),
        ))
    assert len(rows) == (10 if "_all_" in path.name else 1)
    return rows


def main() -> None:
    """Apply one external load at a time and compare with ten simultaneous loads."""
    RUNS.mkdir(exist_ok=True)
    template = startup(0, False).read_text()
    tasks = [make_case(template, rail, 10, 0, "1u") for rail in RAILS]
    for uf in (1, 4.7, 10, 22, 47):
        tasks.append(make_case(template, "all", uf, 0, "1u"))
    for uf in (1, 10):
        tasks.append(make_case(template, "all", uf, 20, "1u"))
    tasks.append(make_case(template, "all", 10, 0, "250n"))
    with ThreadPoolExecutor(4) as pool:
        rows = [row for result in pool.map(measure, tasks) for row in result]
    path = HERE / "charging.csv"
    with path.open("w", newline="", encoding="ascii") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
