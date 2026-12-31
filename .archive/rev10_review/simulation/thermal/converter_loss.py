#!/usr/bin/env -S uv run python
"""Estimate board temperatures with LM76003 losses taken from TI's data sheet."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np

# The solver and its inputs belong to rev10, which this script only reads
REVIEW = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REVIEW.parents[1] / "rev10/simulation/thermal"))
sys.dont_write_bytecode = True

import temperature_maps as maps
from board_model import copper_images, solve
from heat_sources import CASES, HERE, SWITCHES, allocate, read_csv, save_csv
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

OUT = REVIEW / "simulation/thermal/converter_loss"
MAPS = REVIEW / "verification/thermal"
AMBIENT = 25

# Regulated output magnitude and the coil fed by each LM76003
OUTPUTS = {"U4": (15.11, "L3"), "U6": (12.07, "L11")}
# Average coil current at 500 mA per rail for the inverting stages
FULL_COIL_AMPERES = {"U4": 0.963, "U6": 0.873}

# Loss in watts read by eye from the 12 V forced-PWM efficiency curve,
# TI SNVSAK0 Figure 32, at 24 V and 48 V input
CURVE_LIGHT = (0.38, 0.80)
CURVE_HALF_AMPERE = (0.383, 0.818)
# Assumed average switch and coil resistance for current above the curve point
CONDUCTION_OHMS = 0.07
# Internal supply current drawn from the input when BIAS sits at local ground
BIAS_AMPERES = 0.007
# Input voltage at which TI's converter would draw the same bias power from its
# 12 V output at 94% efficiency
BIAS_CREDIT_VOLTS = 12 / 0.94


def curve_loss(span: float, points: tuple[float, float]) -> float:
    """Interpolate the data sheet loss between 24 V and 48 V input."""
    low, high = points
    return low + (span - 24) / 24 * (high - low)


def corrected(
    saved: dict[str, float], bus: float, full: bool, bias: bool
) -> dict[str, float]:
    """Replace the U4 and U6 losses and keep every other heat source.

    Parameters
    ----------
    saved : dict[str, float]
        Loss in watts for each component from the averaged circuit model.
    bus : float
        Converter bus voltage. Each part works across the bus plus its output.
    full : bool
        True for 500 mA per rail, False for 50 mA or no load.
    bias : bool
        Add the loss from connecting BIAS to the local negative ground.

    Returns
    -------
    dict[str, float]
        Loss in watts for each component.
    """
    heat = saved.copy()
    for ref, (output, coil) in OUTPUTS.items():
        span = bus + output
        if full:
            watts = curve_loss(span, CURVE_HALF_AMPERE)
            watts += (FULL_COIL_AMPERES[ref] ** 2 - 0.5**2) * CONDUCTION_OHMS
            # The curve includes the coil, which has its own heat source here
            watts -= saved[coil]
        else:
            watts = curve_loss(span, CURVE_LIGHT)
        if bias:
            watts += BIAS_AMPERES * (span - BIAS_CREDIT_VOLTS)
        heat[ref] = watts
    return heat


def load_cases() -> dict[str, dict[str, float]]:
    """Pair each saved electrical case with both corrected loss estimates."""
    full = {name: allocate(name) for name in CASES}
    light = read_csv(HERE / "light_load/sources.csv")
    saved = {
        "full": (full["plugtyp"], 18.67, True),
        "loss": (full["loss"], 16.94, True),
        "paired50": (
            {r["ref"]: float(r["paired50_mW"]) / 1000 for r in light},
            19.0,
            False,
        ),
        "idle": ({r["ref"]: float(r["idle_mW"]) / 1000 for r in light}, 19.0, False),
    }
    cases = {}
    for name, (heat, bus, is_full) in saved.items():
        for suffix, bias in [("curve", False), ("bias", True)]:
            case = corrected(heat, bus, is_full, bias)
            if name == "loss":
                # The stress case adds 1.5 W divided equally among ten converters
                for ref in OUTPUTS:
                    case[ref] += 0.15
            cases[f"{name}_{suffix}"] = case
    return cases


def draw_map(fields: np.ndarray, row: dict) -> None:
    """Export the full-load map with the BIAS loss included."""
    file_path = OUT / "map.pdf"
    c = Canvas(str(file_path), pagesize=(maps.W, maps.H))
    c.setTitle("REV10 board temperatures with data sheet LM76003 losses")
    maps.label(
        c, 38, 589, "REV 10    /    TEN-RAIL BREADBOARD SUPPLY", 12, maps.TEAL, True
    )
    maps.label(
        c,
        maps.W - 38,
        589,
        "THERMAL ESTIMATE    /    U4 AND U6 LOSS FROM TI DATA SHEET",
        11.5,
        maps.SLATE,
        True,
        "right",
    )
    maps.rule(c, 579)
    maps.label(
        c, 38, 541, f"Board temperature at {AMBIENT} °C ambient", 31, maps.INK, True
    )
    maps.label(
        c,
        maps.W - 38,
        554,
        "19 V at J1    /    Open board",
        15,
        maps.TEAL,
        True,
        "right",
    )
    maps.label(
        c,
        maps.W - 38,
        533,
        f"10 loads × 500 mA    /    {row['source_W']:.2f} W on board",
        14,
        maps.SLATE,
        False,
        "right",
    )
    for x, face, field in zip([61, 611], ["front", "back"], fields, strict=True):
        maps.panel(c, x, face, field + AMBIENT)
    bar = maps.colors(np.linspace(25, 65, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), 61, 100, 490, 14)
    for degrees in range(25, 66, 5):
        x = 61 + (degrees - 25) * 490 / 40
        maps.label(c, x, 85, str(degrees), 11, maps.INK, degrees == 60, "center")
    maps.label(
        c,
        61,
        65,
        "Board surface (°C)     /     5 °C contours     /     X and Y in mm from the front lower left",
        11.3,
        maps.SLATE,
    )
    maps.label(
        c, 611, 104, "Estimated front switch-pad temperatures", 14, maps.INK, True
    )
    for i, ref in enumerate(SWITCHES):
        maps.label(c, 611 + 133 * i, 79, ref, 13, maps.TEAL, True)
        maps.label(
            c, 650 + 133 * i, 78, f"{AMBIENT + row[ref]:.1f} °C", 17, maps.INK, True
        )
    maps.rule(c, 51)
    maps.label(
        c,
        38,
        26,
        "U4 and U6 run hotter than every switch pad. Measure both parts before assigning a continuous rating.",
        12.3,
        maps.INK,
        True,
    )
    maps.label(
        c,
        maps.W - 38,
        26,
        "185 × 115 mm    /    0.5 mm grid",
        11,
        maps.SLATE,
        False,
        "right",
    )
    c.save()
    data = subprocess.check_output(
        ["pdftoppm", "-png", "-singlefile", "-r", "144", str(file_path)]
    )
    assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    file_path.unlink()
    file_path = MAPS / f"converter-loss-{AMBIENT}C.png"
    file_path.write_bytes(data)
    print(f"Saved {file_path}")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    cases = load_cases()
    summary, fields = solve(copper_images(), cases, 0.5, output_dir=OUT)
    for row in summary:
        row["U4_W"] = cases[row["case"]]["U4"]
        row["U6_W"] = cases[row["case"]]["U6"]
    save_csv(
        OUT / "balance.csv",
        [
            {k: round(v, 4) if isinstance(v, float) else v for k, v in row.items()}
            for row in summary
        ],
    )
    nominal = next(
        r for r in summary if r["case"] == "full_bias" and r["environment"] == "open"
    )
    draw_map(fields["full_bias"], nominal)


if __name__ == "__main__":
    main()
