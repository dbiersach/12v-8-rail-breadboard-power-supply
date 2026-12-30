#!/usr/bin/env -S uv run python
"""Draw fanless REV8 temperature maps for two classroom loads."""

import subprocess

import numpy as np
from heat_sources import HERE, read_csv, save_csv
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas
from temperature_maps import INK, OUT, SLATE, TEAL, H, W, colors, label, panel, rule

DATA = HERE / "light_load"
TITLES = {
    "paired50": "±15 V and ±3.3 V at 50 mA per output",
    "positive50": "+15 V and +3.3 V at 50 mA each",
}


def page(c: Canvas, case: str, ambient: int) -> list[dict]:
    """Draw both faces on a common temperature scale."""
    key = f"{case}-{ambient}C"
    c.bookmarkPage(key)
    c.addOutlineEntry(f"{ambient} °C ambient, {TITLES[case]}", key)
    row = next(r for r in read_csv(DATA / "electrical.csv") if r["case"] == case)
    label(
        c,
        38,
        587,
        "REV8     /     FANLESS BOARD     /     STEADY-STATE MODEL",
        13,
        TEAL,
        True,
    )
    label(
        c,
        W - 38,
        587,
        "19 V AT J1     /     ALL TEN CONVERTERS ENABLED",
        13,
        SLATE,
        True,
        "right",
    )
    rule(c, 578)
    label(c, 38, 538, TITLES[case], 29, INK, True)
    label(c, W - 38, 550, f"{ambient} °C ambient", 18, INK, True, "right")
    label(
        c,
        W - 38,
        530,
        f"{float(row['board_W']):.3f} W of board heat",
        14,
        SLATE,
        False,
        "right",
    )
    rows = []
    for x, face in [(61, "front"), (611, "back")]:
        field = np.loadtxt(DATA / f"{case}_{face}_rise.csv", delimiter=",") + ambient
        rows.append(
            {
                "case": case,
                "ambient_C": ambient,
                **panel(c, x, face, field, light_load=True),
            }
        )
    bar = colors(np.linspace(25, 80, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), 61, 100, 490, 14)
    for i in range(12):
        label(c, 61 + 490 * i / 11, 84, f"{20 + i * 2.5:g}", 11, SLATE, True, "center")
    label(
        c,
        61,
        63,
        "Board surface (°C)     /     2.5 °C contours     /     Axes in mm",
        13,
        SLATE,
        True,
    )
    pads = {
        r["ref"]: float(r["rise_K"]) + ambient
        for r in read_csv(DATA / f"{case}_pads.csv")
    }
    label(c, 611, 105, "Mean pad temperatures", 13, SLATE, True)
    for i, ref in enumerate(("U12", "U5", "U13", "R123")):
        label(c, 611 + 130 * i, 75, ref, 13, TEAL, True)
        label(c, 655 + 130 * i, 74, f"{pads[ref]:.1f} °C", 17, INK, True)
    rule(c, 49)
    label(
        c,
        38,
        23,
        "Crosses mark the hottest grid cells. Pad averages can be lower.",
        14,
        INK,
        True,
    )
    label(
        c,
        W - 38,
        23,
        "Assumes a ventilated guard. Verify temperatures on hardware.",
        13,
        SLATE,
        False,
        "right",
    )
    c.showPage()
    return rows


def main() -> None:
    """Save a bookmarked PDF, paired views and surface statistics."""
    OUT.mkdir(parents=True, exist_ok=True)
    file_path = OUT / "REV8-50mA-maps.pdf"
    canvas = Canvas(str(file_path), pagesize=(W, H))
    canvas.setTitle("REV8 fanless temperatures with 50 mA classroom loads")
    rows = []
    names = []
    for case in TITLES:
        for ambient in (25, 30, 20):
            rows.extend(page(canvas, case, ambient))
            names.append(f"{case}-{ambient}C")
    canvas.save()
    print(f"Saved {file_path}")
    save_csv(OUT / "surface-50mA.csv", rows)
    for i, stem in enumerate(names, 1):
        data = subprocess.check_output(
            [
                "pdftoppm",
                "-png",
                "-singlefile",
                "-r",
                "144",
                "-f",
                str(i),
                "-l",
                str(i),
                str(file_path),
            ],
            stderr=subprocess.PIPE,
        )
        assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
        output = OUT / f"{stem}.png"
        output.write_bytes(data)
        assert output.read_bytes() == data
        with Image.open(output) as saved:
            saved.load()
            assert saved.size == (2 * W, 2 * H)
        print(f"Saved {output}")


if __name__ == "__main__":
    main()
