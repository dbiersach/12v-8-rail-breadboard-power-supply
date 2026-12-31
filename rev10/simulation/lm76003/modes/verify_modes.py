#!/usr/bin/env -S uv run python
"""Check Rev 10 mode tables, optional TI curves and LTspice startup traces."""

import argparse
import csv
import itertools
import math
import re
from pathlib import Path

from sweep import HERE, OPTIONS, RUNS, case_names


def records(path: Path) -> list[dict[str, str]]:
    """Read a study table."""
    with path.open(encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def verify_auto_curve(path: Path) -> None:
    """Compare the automatic mode loss samples with TI SNVSAK0A Figure 31."""
    import pdfplumber

    source = (HERE / "modes.inc").read_text()
    with pdfplumber.open(path) as pdf:
        page = pdf.pages[31]
        curves = [
            c for c in page.curves if len(c["pts"]) == 38 and 310 < c["top"] < 320
        ]
        assert len(curves) == 3
        for voltage, curve in zip((24, 48), curves[:2], strict=True):
            match = re.search(rf"auto{voltage}\(a\) table\(a,(.*)\)", source)
            assert match
            values = [float(x) for x in match[1].split(",")]
            for a, w in zip(values[::2], values[1::2], strict=True):
                # The horizontal axis spans 1 mA through 5 A on a logarithmic scale
                x = 94.7764 + 187.5821 * math.log(a / 0.001, 5000)
                xp, yp = min(curve["pts"], key=lambda point: abs(point[0] - x))
                assert abs(xp - x) < 0.5
                eta = 1.2 * (421.8438 - yp) / 132.9842
                assert abs(12 * a * (1 / eta - 1) - w) < 0.00001
    print("Both Auto tables reproduce the digitized Figure 31 points.")


def verify_traces() -> None:
    """Read uncompressed Windows LTspice 26.2.1 transient data with float32 traces."""
    import numpy as np

    for model in ("output", "diode500", "diode300"):
        path = RUNS / ("mode_" + model) / "plugtyp.raw"
        with path.open("rb") as handle:
            marker = "Binary:\n".encode("utf-16-le")
            header, found, _ = handle.read(65536).partition(marker)
        assert found
        text = header.decode("utf-16-le")
        assert "Flags: real forward nocompression" in text
        names = [
            line.split()[1] for line in text.split("Variables:\n")[-1].splitlines()
        ]
        data = np.memmap(
            path,
            mode="r",
            offset=len(header) + len(marker),
            dtype=[("time", "<f8"), ("traces", "<f4", len(names) - 1)],
        )
        t = data["time"]
        assert abs(t[-1] - 0.275) < 1e-9 and np.all(np.diff(t) >= 0)
        for n, rail in [(4, 15), (6, 12)]:
            bias = -data["traces"][:, names.index(f"V(rawn{rail})") - 1]
            if model != "output":
                bias += data["traces"][:, names.index(f"V(bp{n})") - 1]
            duration = np.diff(t)[bias[:-1] < -0.3].sum() * 1000
            print(
                f"{model} U{n} minimum {bias.min():.6f} V, {duration:.3f} ms below -0.3 V"
            )
            if model == "output":
                assert abs(duration - ({4: 20.21, 6: 15.79}[n])) < 0.1
            else:
                assert duration == 0


def verify_tables() -> None:
    """Check power, thermal ordering, coverage and the fitted reference."""
    electrical = records(HERE / "operating_points.csv")
    surfaces = records(HERE / "surfaces.csv")
    expected = {(name, case) for name in OPTIONS for case in case_names(name)}
    assert len(expected) == len(electrical)
    assert {(r["model"], r["case"]) for r in electrical} == expected
    powers = {}
    for r in electrical:
        key = r["model"], r["case"]
        watts = float(r["board_W"])
        assert abs(float(r["jack_W"]) - float(r["socket_W"]) - watts) < 2e-8
        assert float(r["max_error_pct"]) < 5
        if r["case"].startswith("plug"):
            assert 43.8 < float(r["socket_W"]) < 44
        powers[key] = watts
    expected.update({("zero", c) for c in ("plugtyp", "plugmin", "plugmax")})
    temperatures = {
        (r["model"], r["case"], int(r["h_each_W_m2K"])): float(r["front_C"])
        for r in surfaces
    }
    assert len(temperatures) == len(surfaces) == 5 * len(expected)
    for name, case in expected:
        peaks = [temperatures[name, case, h] for h in (8, 12, 16, 24, 48)]
        assert all(a > b for a, b in itertools.pairwise(peaks))
    for r in surfaces:
        if r["model"] != "zero":
            assert abs(float(r["board_W"]) - powers[r["model"], r["case"]]) < 0.000001
        assert float(r["front_C"]) >= float(r["rear_C"])
    for r in records(HERE.parent / "temperatures.csv"):
        if (
            r["model"] == "bias"
            and r["cooling"] == "open"
            and ("fitted", r["case"]) in expected
        ):
            assert (
                abs(temperatures["fitted", r["case"], 8] - float(r["front_C"])) < 0.001
            )
    print(f"Checked {len(electrical)} LTspice rows and {len(surfaces)} thermal rows.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ti", type=Path)
    parser.add_argument("--raw", action="store_true")
    parser.add_argument("--tables", action="store_true")
    args = parser.parse_args()
    if args.ti:
        verify_auto_curve(args.ti.resolve())
    if args.raw:
        verify_traces()
    if args.tables or not (args.ti or args.raw):
        verify_tables()
