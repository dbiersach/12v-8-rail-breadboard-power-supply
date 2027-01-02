#!/usr/bin/env -S uv run python
"""Screen J6 input margin with stock resistor values and an extra local clamp."""

import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from check_inputs import HERE, RUNS, fault, run
from match_shunt import compensated, step


def extra_clamp(added: bool, temp: int) -> Path:
    """Check a diode to the board return at U24 pin 2 with AUX5 discharged."""
    deck = fault("n_offwrong1", 0, 0, temp)
    path = RUNS / f"local_{int(added)}_{temp}c.cir"
    b = deck.read_text(encoding="ascii")
    if added:
        b = b.replace(".end", """Dlocal local g MDD_SS34
.save I(Dlocal)
.meas tran added MAX I(Dlocal) FROM 1u TO 4m
.end""")
    path.write_text(b, encoding="ascii")
    return path


def drop(resistance: int, shunt: int, extra_mohm: int) -> Path:
    """Increase only the route resistance to quantify the remaining voltage margin."""
    source = step("resistance", resistance, shunt)
    path = RUNS / f"margin_{resistance}r_{shunt}m_{extra_mohm}m.cir"
    b = source.read_text(encoding="ascii").replace("Rroute fused out 80m", f"Rroute fused out {80+extra_mohm}m")
    path.write_text(b, encoding="ascii")
    return path


def main() -> None:
    """Save each comparison in the same units as the parent decks."""
    RUNS.mkdir(exist_ok=True)
    cases = [extra_clamp(added, temp) for added in (False, True) for temp in (0, 27, 75)]
    for mode in ("p_coil", "p_offwrong1"):
        for temperature, shift in [(27, 0), (0, .05), (75, .05)]:
            cases.append(compensated(fault(mode, 130, shift, temperature)))
    cases.append(compensated(fault("p_wrong1", 130)))
    cases.extend([drop(0, 50, 5), drop(130, 56, 0), drop(130, 56, 5)])
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(run, cases))
    path = HERE / "margin.csv"
    with path.open("w", newline="", encoding="ascii") as f:
        fields = list(dict.fromkeys(key for row in rows for key in row))
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} rows to {path}")


if __name__ == "__main__":
    main()
