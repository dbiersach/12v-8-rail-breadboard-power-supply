#!/usr/bin/env -S uv run python
"""Sweep independent resistor tolerances in the Rev 10 positive J6 sense path."""

import csv
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

from check_inputs import HERE, RUNS, accuracy, run


def variants(ohms: int, shunt: int, tolerance: float) -> list[Path]:
    """Enumerate all endpoints of the three resistor intervals at 27 °C."""
    base = accuracy(False, ohms, shunt).read_text(encoding="ascii")
    decks = []
    for a, b, c in product((-1, 1), repeat=3):
        if ohms == 0 and (a != 1 or b != 1):
            continue
        body = base.replace(f"tap {shunt}m\n", f"tap {shunt*(1+.01*c):.6f}m\n")
        if ohms:
            body = body.replace(f"probe4 {ohms}\n", f"probe4 {ohms*(1+tolerance*a):.6f}\n")
            body = body.replace(f"probe5 {ohms}\n", f"probe5 {ohms*(1+tolerance*b):.6f}\n")
        path = RUNS / f"tolerance_{ohms}r_{shunt}m_{int(1000*tolerance)}_{a}_{b}_{c}.cir"
        path.write_text(body, encoding="ascii")
        decks.append(path)
    return decks


def main() -> None:
    """Save the fixed ramp crossing times as currents in amperes."""
    RUNS.mkdir(exist_ok=True)
    cases = []
    for values in [(0, 50, 0), (10, 50, .01), (133, 56, .001), (133, 56, .01), (130, 56, .01)]:
        cases.extend(variants(*values))
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(run, cases))
    path = HERE / "tolerances.csv"
    with path.open("w", newline="", encoding="ascii") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} results to {path}")


if __name__ == "__main__":
    main()
