#!/usr/bin/env -S uv run python
"""Generate LTspice copies for Rev 10 supply and switching-mode comparisons."""

import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from run_cases import ELECTRICAL, RUNS, prepare, run

# Fraction of 500 kHz, automatic mode, output-fed BIAS, idealized switch
OPTIONS = {
    "fitted": (1, 0, 0, 0),
    "output": (1, 0, 1, 0),
    "auto": (1, 1, 0, 0),
    "both": (1, 1, 1, 0),
    "pwm400": (0.8, 0, 1, 0),
    "pwm300": (0.6, 0, 1, 0),
    "floor": (1, 0, 0, 1),
    "diode500": (1, 1, 1, 0),
    "diode300": (0.6, 0, 1, 0),
    "local400": (0.8, 0, 0, 0),
    "local300": (0.6, 0, 0, 0),
}


def case_names(name: str) -> list[str]:
    """Use all three plug voltages for every comparison."""
    cases = ["plugtyp", "plugmin", "plugmax"]
    if name != "floor":
        cases.extend(["idle", "paired50"])
    if name in ("both", "pwm300", "output", "diode500", "diode300", "local300"):
        cases.extend(["stress", "dip"])
    return cases


def setup(name: str) -> list[Path]:
    """Prepare relative includes and measure the candidate BIAS voltage at startup."""
    ratio, automatic, feed, ideal = OPTIONS[name]
    model = "mode_" + name
    directory = RUNS / model
    directory.mkdir(exist_ok=True, parents=True)
    source = (ELECTRICAL / "supply.inc").read_text()
    source, count = re.subn(r"^Bdraw[46] .*?$", "", source, flags=re.MULTILINE)
    assert count == 2
    diode = name in ("diode500", "diode300")
    if feed and not diode:
        # Effective local 1 µF bypass in parallel with the reservoir bank
        for n, rail in [(4, 15), (6, 12)]:
            source += f"\nCbias{n} 0 rawn{rail} 1u Rser=10m"
    source += (
        f"\n.param ratio={ratio} automatic={automatic} feed={feed} ideal={ideal}\n"
    )
    source += ".include modes.inc\n"
    (directory / "supply.inc").write_text(source, encoding="ascii")
    curves = (HERE.parent / "loss.inc").read_text().split(".func stage_loss")[0]
    equations = (HERE / "modes.inc").read_text()
    if diode:
        # Diode anode at board GND, bypass and bleed referenced to the local return
        equations = equations.split("Bfeed4")[0]
        equations += ".model BLOCK D(Ron=.1 Roff=100Meg Vfwd=.35)\n"
        equations = equations.replace("external(o))", "external(pin))")
        for function in ("supply_loss(v,o,i", "diss(v,o,i", "draw(v,o,i"):
            equations = equations.replace(function, function + ",pin")
        for n, rail in [(4, 15), (6, 12)]:
            pin = f"V(bp{n},rawn{rail})"
            equations = equations.replace(f",V(ramp{n}))", f",{pin},V(ramp{n}))")
            equations += (
                f"Dfeed{n} 0 an{n} BLOCK\nRfeed{n} an{n} bp{n} 4.7\n"
                f"Cbias{n} bp{n} rawn{rail} 1u Rser=10m\n"
                f"Rbleed{n} bp{n} rawn{rail} 100k\n"
                f"Bfeed{n} bp{n} rawn{rail} I=external({pin})*bias_i(V(ctrl{n}))*V(ramp{n})\n"
            )
    (directory / "modes.inc").write_text(curves + equations, encoding="ascii")
    jobs = []
    for case in case_names(name):
        path = prepare(model, case)
        deck = path.read_text()
        for n, rail in [(4, 15), (6, 12)]:
            # Return BIAS power to the device heat term exactly once
            marker = f"*V(ctrl{n})) FROM"
            assert deck.count(marker) == 1
            deck = deck.replace(marker, f"*V(ctrl{n})-V(rawn{rail})*I(Bfeed{n})) FROM")
            deck = deck.replace(".save ", f".save I(Bfeed{n}) ", 1)
            extra = (
                f".meas tran raw{n}max MAX V(rawn{rail}) FROM 0 TO 275m\n"
                f".meas tran raw{n}min MIN V(rawn{rail}) FROM 0 TO 275m\n"
                f".meas tran feed{n} AVG I(Bfeed{n}) FROM 274m TO 275m\n"
            )
            deck = deck.replace("\n.end", "\n" + extra + ".end")
            if diode:
                deck = deck.replace(f"I(Bfeed{n})", f"I(Dfeed{n})")
                deck = deck.replace(".save ", f".save V(bp{n}) ", 1)
                deck = deck.replace(
                    "\n.end",
                    f"\n.meas tran bias{n}min MIN V(bp{n},rawn{rail}) FROM 0 TO 275m\n"
                    f".meas tran bias{n}max MAX V(bp{n},rawn{rail}) FROM 0 TO 275m\n.end",
                )
        path.write_text(deck, encoding="ascii")
        jobs.append(path)
    return jobs


if __name__ == "__main__":
    jobs = [path for name in (sys.argv[2:] or OPTIONS) for path in setup(name)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(run, jobs))
