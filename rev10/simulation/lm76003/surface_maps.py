#!/usr/bin/env -S uv run python
"""Plot the two LM76003 loss assumptions on the Rev 10 copper geometry."""

import sys

import numpy as np
from PIL import Image
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas
from summarize import RUNS, THERMAL, collect, copper_images, solve

sys.path.insert(0, str(THERMAL))
from temperature_maps import OUT, H, W, colors, label, panel


def main() -> None:
    """Write a separate page for each loss assumption and load."""
    loads = {}
    titles = {}
    for case, load in (
        ("plugtyp", "500 mA on all ten rails"),
        ("idle", "No external loads"),
        ("paired50", "50 mA each on ±15 V and ±3.3 V"),
        ("positive50", "50 mA each on +15 V and +3.3 V"),
    ):
        for model, description in (
            ("bias", "TI curve with 7 mA BIAS allowance"),
            ("curve", "TI curve alone"),
        ):
            name = f"{model}_{case}"
            loads[name] = collect(model, case)[1]
            titles[name] = (load, description)
    _, fields = solve(copper_images(), loads, 0.5, output_dir=RUNS)
    file_path = OUT / "Rev10-LM76003-surfaces.pdf"
    c = Canvas(str(file_path), pagesize=(W, H))
    c.setTitle("Rev 10 open board at 25 °C with LM76003 stage losses")
    for name, (front, back) in fields.items():
        load, description = titles[name]
        c.bookmarkPage(name)
        c.addOutlineEntry(f"{load}, {description}", name)
        label(c, 50, 565, load, 29, bold=True)
        label(
            c,
            50,
            531,
            f"Rev 10   /   {description}   /   {name.split('_')[1]}.cir   /   {sum(loads[name].values()):.3f} W on the PCB",
            17,
        )
        panel(c, 61, "front", front + 25)
        panel(c, 611, "back", back + 25)
        bar = colors(np.linspace(25, 65, 1024)[None, :])
        c.drawImage(ImageReader(Image.fromarray(bar)), 61, 100, 490, 14)
        for deg in range(25, 66, 5):
            label(c, 57 + (deg - 25) * 490 / 40, 81, str(deg))
        label(
            c,
            611,
            105,
            "Board surface in °C at 25 °C ambient. Rear view has J1 at right.",
            14,
        )
        label(
            c,
            61,
            42,
            "0.5 mm mesh, 8 W/(m²·K) per face. Crosses mark peaks. Verify accessible temperatures before sustained loading or student access.",
            14,
        )
        c.showPage()
    c.save()
    print(f"Saved {file_path}")


if __name__ == "__main__":
    main()
