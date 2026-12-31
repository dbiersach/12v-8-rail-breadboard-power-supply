#!/usr/bin/env -S uv run python
"""Check J6 asymmetry and turn-on currents with the averaged supply model."""

import csv
import re
import subprocess
import sys
from pathlib import Path

from compare_paths import HERE, OPTIONS, RUNS

ROOT = HERE.parents[1]


def create_pair(name: str) -> Path:
    """Combine a copy of the full supply with a pair of opposing load ramps."""
    option = OPTIONS[name]
    folder = RUNS / "pair"
    folder.mkdir(exist_ok=True, parents=True)
    source = (ROOT / "supply.inc").read_text(encoding="utf-8")
    source = source.replace(" 78m\n", f" {option.fuse}m\n")
    for index in [3, 4]:
        source = re.sub(
            rf"^(Rw{index} .*)50m$",
            rf"\g<1>{option.contact}m",
            source,
            flags=re.MULTILINE,
        )
    if not option.trim:
        source = source.replace("3.329411765*", "3.3882353*").replace(
            "3.338461538*", "3.369230769*"
        )
        source = source.replace("Rfb2 rawp3v3 0 28.3k", "Rfb2 rawp3v3 0 28.8k").replace(
            "Rfb13 0 rawn3v3 217", "Rfb13 0 rawn3v3 219"
        )
    if option.capacitors == 1:
        source = re.sub(r"^Cextra(2 |13 ).+$", "", source, flags=re.MULTILINE)
    assert source.count(f" {option.fuse}m\n") >= 8
    include = folder / f"{name}.inc"
    include.write_text(source, encoding="utf-8")
    full = (ROOT / "full.cir").read_text(encoding="utf-8")
    header = full[full.index(".param") : full.index(".include")]
    deck = f"""* Rev 10 J6 shared return, {name}
{header}.include {name}.inc
Ip3 p3v3_out ret PWL(0 0 251m 0 252m 25m 255m 25m 255.01m 500m 265m 500m 265.01m 25m)
In3 ret n3v3_out PWL(0 0 251m 0 252m 25m 260m 25m 260.01m 500m 270m 500m 270.01m 25m)
Rreturn ret 0 {option.common}m
Ip9 p9v_out ret9 PWL(0 0 251m 0 252m 50m)
In9 ret9 n9v_out PWL(0 0 251m 0 252m 50m)
Rreturn9 ret9 0 35m
.options plotwinsize=0 method=gear threads=1
.temp 27
.save V(p3v3_out) V(n3v3_out) V(ret) V(bus) I(RF2x) I(RF13x) I(Blim)
.tran 0 275m 0 1u uic
.meas tran start_f13 MAX abs(I(RF2x)) FROM 0 TO 250m
.meas tran start_f14 MAX abs(I(RF13x)) FROM 0 TO 250m
.meas tran start_u12 MAX I(Blim) FROM 0 TO 250m
"""
    for label, end in zip(
        ["light", "positive", "both", "negative", "recovery"],
        range(255, 276, 5),
        strict=True,
    ):
        for symbol, node in [
            ("p", "p3v3_out,ret"),
            ("n", "n3v3_out,ret"),
            ("r", "ret"),
        ]:
            deck += (
                f".meas tran {symbol}_{label} AVG V({node}) FROM {end - 1}m TO {end}m\n"
            )
    path = folder / f"{name}.cir"
    path.write_text(deck + ".end\n", encoding="ascii")
    return path


def run_pair(name: str) -> dict:
    """Check the signed return shift against the expected current imbalance."""
    path = create_pair(name)
    if sys.argv[1] != "tables":
        subprocess.run(
            [str(Path(sys.argv[1]).resolve(strict=True)), "-b", path.name],
            cwd=path.parent,
            check=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
            timeout=240,
        )
    log = path.with_suffix(".log").read_text(encoding="latin1").lower()
    assert "fail" not in log and "total elapsed" in log
    values = {
        k: float(v)
        for k, v in re.findall(
            r"^(\w+): .*?=([-+.0-9e]+) from", log, flags=re.MULTILINE
        )
    }
    assert len(values) == 18
    shift = 0.475 * OPTIONS[name].common / 1000
    assert (
        abs(values["r_positive"] - shift) < 1e-6
        and abs(values["r_negative"] + shift) < 1e-6
    )
    return {"option": name, **values}


if __name__ == "__main__":
    results = [
        run_pair(n)
        for n in (
            "fitted",
            "leads",
            "leads_filter_trim",
            "leads_filter_trim153",
            "routed",
            "routed153",
            "routed_standard",
            "reference_copper",
        )
    ]
    table = HERE / "pair.csv"
    with table.open("w", encoding="ascii", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=list(results[0]), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {table}")
