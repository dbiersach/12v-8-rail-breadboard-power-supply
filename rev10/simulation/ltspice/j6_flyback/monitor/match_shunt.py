#!/usr/bin/env -S uv run python
"""Compare the fitted Rev 10 U23 channel with a gain-compensated resistor pair."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import re

from check_inputs import HERE, RUNS, OUTPUTS, accuracy, fault, fixture, run


def compensated(source: Path) -> Path:
    """Use the larger shunt and let the TI model drive the trip decision."""
    net = source.read_text(encoding="ascii")
    assert "Rshunt local tap 50m" in net
    net = net.replace("Rshunt local tap 50m", "Rshunt local tap 56m")
    if "Bmon target" in net:
        net = re.sub(r"^Bmon .*\nRbw .*\nCbw .*\n", "Emon mon 0 sense gin 1\n", net, flags=re.M)
    path = source.with_name("pair_" + source.name)
    path.write_text(net, encoding="ascii")
    return path


def step(path_type: str, resistance: int, shunt: int) -> Path:
    """Retain ripple and dip measurements with the private monitor model connected."""
    source = OUTPUTS / f"p_quiet_flyback_{path_type}.cir"
    b = source.read_text(encoding="ascii").split("* Behavioral gain")[0]
    b = b.replace(".include peak_pwm.inc", ".include ../../outputs/peak_pwm.inc")
    b = b.replace("Rshunt local tap 50m", f"Rshunt local tap {shunt}m")
    b = re.sub(r"^Ib(local|tap) .*\n", "", b, flags=re.M)
    b += fixture(False, False, resistance, 0)
    b += """
.meas tran cmp_max MAX V(sense,gin) FROM 3.3m TO 6m
.meas tran cmp_500 AVG V(sense,gin) FROM 5.3m TO 5.5m
.end
"""
    path = RUNS / f"load_{path_type}_{resistance}r_{shunt}m.cir"
    path.write_text(b, encoding="ascii")
    return path


def main() -> None:
    """Compare fitted and hypothetical values in the same electrical cases."""
    RUNS.mkdir(exist_ok=True)
    cases = [accuracy(False, 133, 56)]
    for name in ("p_coil", "p_offwrong1", "p_wrong1", "p_feed1"):
        cases.append(compensated(fault(name, 133)))
        if name in ("p_coil", "p_offwrong1"):
            for temp in (0, 75):
                cases.append(compensated(fault(name, 133, .05, temp)))
    for label in ("nom", "resistance"):
        for r, shunt in [(0, 50), (133, 56)]:
            cases.append(step(label, r, shunt))
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(run, cases))
    path = HERE / "paired.csv"
    with path.open("w", newline="", encoding="ascii") as f:
        keys = list(dict.fromkeys(k for row in rows for k in row))
        writer = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} results to {path}")


if __name__ == "__main__":
    main()
