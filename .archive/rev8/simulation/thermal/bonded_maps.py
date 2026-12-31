#!/usr/bin/env -S uv run python
"""Draw REV8 surface temperatures for four bonded heatsinks."""

import subprocess

import numpy as np
from heat_sources import HERE, read_csv, save_csv
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas
from temperature_maps import INK, OUT, SLATE, TEAL, H, W, colors, label, panel, rule

DATA = HERE / "four_heatsinks/open_board"
TITLES = {
    "plugtyp": "Ten outputs at 500 mA each",
    "paired50": "±15 V and ±3.3 V at 50 mA each",
    "positive50": "+15 V and +3.3 V at 50 mA each",
    "loss": "Extra loss with shutdown omitted",
    "idle": "Ten outputs enabled at idle",
}


def page(c: Canvas, case: str, ambient: int) -> list[dict]:
    """Draw both faces on a common temperature scale."""
    key = f"{case}-{ambient}C"
    c.bookmarkPage(key)
    c.addOutlineEntry(f"{ambient} °C ambient, {TITLES[case]}", key)
    row = next(
        r
        for r in read_csv(DATA / "balance.csv")
        if r["case"] == case and r["environment"] == "open"
    )
    label(
        c,
        38,
        587,
        "REV8     /     OPEN BOARD ON STANDOFFS     /     FOUR BONDED HEATSINKS",
        13,
        TEAL,
        True,
    )
    label(
        c,
        W - 38,
        587,
        "MODEL     /     60 K/W PER SINK     /     BOTH FACES 8 W/(m²·K)",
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
        f"{float(row['source_W']):.3f} W of board heat",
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
                **panel(c, x, face, field, bonded=True),
            }
        )
    bar = colors(np.linspace(25, 80, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), 61, 100, 490, 14)
    for i in range(12):
        label(c, 61 + 490 * i / 11, 84, f"{25 + i * 5:g}", 11, SLATE, True, "center")
    label(
        c,
        61,
        63,
        "Board surface (°C)     /     5 °C contours     /     Axes in mm",
        13,
        SLATE,
        True,
    )
    pads = {
        r["ref"]: float(r["rise_K"]) + ambient
        for r in read_csv(DATA / f"{case}_pads.csv")
    }
    label(c, 611, 105, "Mean pad temperatures", 13, SLATE, True)
    for i, ref in enumerate(("U12", "U5", "U18", "U17")):
        label(c, 611 + 130 * i, 75, ref, 13, TEAL, True)
        label(c, 655 + 130 * i, 74, f"{pads[ref]:.1f} °C", 17, INK, True)
    rule(c, 49)
    label(
        c,
        38,
        23,
        "Crosses mark PCB peaks. The model excludes fin and junction temperatures.",
        14,
        INK,
        True,
    )
    label(
        c,
        W - 38,
        23,
        "Verify installed cooling before assigning a continuous rating.",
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
    file_path = OUT / "REV8-four-heatsinks.pdf"
    canvas = Canvas(str(file_path), pagesize=(W, H))
    canvas.setTitle("REV8 board temperatures with four bonded heatsinks")
    rows = []
    names = []
    for case in TITLES:
        for ambient in (
            (25, 30, 20) if case == "plugtyp" else (30,) if case == "loss" else (25, 30)
        ):
            rows.extend(page(canvas, case, ambient))
            names.append(f"bonded-{case}-{ambient}C")
    canvas.save()
    print(f"Saved {file_path}")
    save_csv(OUT / "surface-four-heatsinks.csv", rows)
    for i, stem in enumerate(names, 1):
        if i not in (1, 2, 4):
            continue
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
