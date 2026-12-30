#!/usr/bin/env -S uv run python
"""Draw paired plan views and export one PNG per thermal scenario."""

from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np
from board_model import HEIGHT, HOLES, WIDTH, pads, vias
from heat_sources import HERE, ROOT, STAGES, SWITCHES, XY, read_csv, save_csv
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from scipy.ndimage import distance_transform_edt, zoom

OUT = ROOT / "verification/thermal"
INK = "#102c42"
TEAL = "#006960"
SLATE = "#415b6c"
PALE = "#d4e1e8"
WHITE = "#ffffff"
RAMP = [
    "#211e54",
    "#2a408f",
    "#1569aa",
    "#0096a7",
    "#69c3a8",
    "#eade82",
    "#fb994a",
    "#dc4031",
    "#a21e40",
    "#781641",
    "#511238",
    "#2c0b2e",
]
RGB = np.array([[int(code[i : i + 2], 16) for i in [1, 3, 5]] for code in RAMP])
LANDS = pads()
VIAS = vias()
S = 2.68
BW, BH = WIDTH * S, HEIGHT * S
W, H = 1152, 616
FIGURES = [("plugtyp", 30), ("plugtyp", 25), ("plugtyp", 20), ("loss", 30)]
for tag, name in [("Regular", "calibri.ttf"), ("Bold", "calibrib.ttf")]:
    font_path = Path("C:/Windows/Fonts") / name
    if font_path.exists():
        pdfmetrics.registerFont(TTFont(tag, str(font_path)))
    else:
        pdfmetrics.registerFont(
            pdfmetrics.Font(
                tag,
                "Helvetica-Bold" if tag == "Bold" else "Helvetica",
                "WinAnsiEncoding",
            )
        )


def colors(values: np.ndarray) -> np.ndarray:
    knots = np.arange(25, 81, 5)
    return np.stack([np.interp(values, knots, v) for v in RGB.T], axis=2).astype(
        np.uint8
    )


def image(values: np.ndarray) -> ImageReader:
    """Interpolate the half-millimeter grid for display and trace 5 °C isotherms."""
    nearest = distance_transform_edt(
        np.isnan(values), return_distances=False, return_indices=True
    )
    enlarged = zoom(values[tuple(nearest)], 4, order=1, grid_mode=True, mode="nearest")
    rgb = colors(enlarged)
    band = np.floor(enlarged / 5)
    edge = np.zeros_like(enlarged, dtype=bool)
    edge[1:] |= np.diff(band, axis=0) != 0
    edge[:, 1:] |= np.diff(band, axis=1) != 0
    rgb[edge] = rgb[edge] * 0.75 + 255 * 0.25
    return ImageReader(Image.fromarray(rgb[::-1]))


def label(
    c: Canvas,
    x: float,
    y: float,
    s: str,
    size: float = 12,
    color: str = INK,
    bold: bool = False,
    align: str = "left",
) -> None:
    c.setFillColor(HexColor(color))
    c.setFont("Bold" if bold else "Regular", size)
    {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}[
        align
    ](x, y, s)


def rule(c: Canvas, y: float) -> None:
    c.setStrokeColor(HexColor(PALE))
    c.setLineWidth(0.85)
    c.line(38, y, W - 38, y)


def tag(
    c: Canvas, x: float, y: float, s: str, dx: float, dy: float, peak: bool = False
) -> None:
    """Place the leader on the exact board location."""
    tx, ty = x + dx, y + dy
    width = pdfmetrics.stringWidth(s, "Bold", 11.7) + 12
    c.setStrokeColor(HexColor(INK))
    c.setLineWidth(2.2)
    c.line(x, y, tx, ty)
    c.setStrokeColor(HexColor(WHITE))
    c.setLineWidth(0.85)
    c.line(x, y, tx, ty)
    c.setFillColor(HexColor(INK))
    c.roundRect(tx - width / 2, ty - 8, width, 16, 3, fill=1, stroke=0)
    label(c, tx, ty - 4, s, 11.7, WHITE, True, "center")
    if peak:
        for color, w in [(INK, 3.4), (WHITE, 1.5)]:
            c.setLineWidth(w)
            c.setStrokeColor(HexColor(color))
            c.line(x - 5, y, x + 5, y)
            c.line(x, y - 5, x, y + 5)
    else:
        c.setStrokeColor(HexColor(INK))
        c.setFillColor(HexColor(WHITE))
        c.setLineWidth(1.5)
        c.circle(x, y, 4.2, stroke=1, fill=1)
        c.setFillColor(HexColor(TEAL))
        c.circle(x, y, 2, stroke=0, fill=1)


def panel(
    c: Canvas,
    x0: float,
    face: str,
    field: np.ndarray,
    light_load: bool = False,
    bonded: bool = False,
) -> dict:
    bottom = face == "back"
    side = -1 if bottom else 1
    y0 = 175

    def point(x, y):
        return x0 + (WIDTH - x if bottom else x) * S, y0 + y * S

    j, i = np.unravel_index(np.nanargmax(field), field.shape)
    px, py = (i + 0.5) / 2, (j + 0.5) / 2
    title = "Underside" if bottom else "Component side"
    label(c, x0, y0 + BH + 14, title, 19, INK, True)
    label(
        c,
        x0 + BW,
        y0 + BH + 14,
        f"Mean {np.nanmean(field):.1f} °C     Peak {np.nanmax(field):.1f} °C",
        14,
        INK,
        True,
        "right",
    )
    # The classroom map uses 20 to 47.5 °C and a 2.5 °C contour interval
    display = 25 + 2 * (field - 20) if light_load else field
    c.drawImage(image(display[:, ::-1] if bottom else display), x0, y0, BW, BH)
    c.saveState()
    path = c.beginPath()
    path.rect(x0, y0, BW, BH)
    c.clipPath(path, stroke=0)
    c.setLineWidth(0.45)
    c.setStrokeColor(HexColor(INK))
    c.setStrokeAlpha(0.33)
    c.setFillColor(HexColor(INK))
    c.setFillAlpha(0.15)
    if not bottom:
        for lands in LANDS.values():
            for _, x, y, w, h, _ in lands:
                u, v = point(x, y)
                c.rect(u - w * S / 2, v - h * S / 2, w * S, h * S, stroke=0, fill=1)
        for ref, (x, y) in XY.items():
            if ref.startswith("L") and ref[1:].isdigit() and ref not in ("L6", "L5"):
                w, h = (13, 12.5) if ref == "L7" else (11, 10)
                u, v = point(x, y)
                c.roundRect(
                    u - w * S / 2, v - h * S / 2, w * S, h * S, 2, stroke=1, fill=0
                )
    else:
        for x, y, d in VIAS:
            c.circle(*point(x, y), max(0.49, d * S / 2), stroke=0, fill=1)
    for k in range(2, 7):
        x, y = XY["J" + str(k)]
        u, v = point(x, y + 2.54)
        c.rect(u - 4, v - 10, 8, 20, stroke=1, fill=0)
    c.restoreState()
    for hx, hy in HOLES:
        c.setFillColor(HexColor(WHITE))
        c.setStrokeColor(HexColor(INK))
        c.setLineWidth(0.6)
        c.circle(*point(hx, hy), 1.75 * S, fill=1, stroke=1)
    c.setStrokeColor(HexColor(INK))
    c.setLineWidth(0.7)
    c.rect(x0, y0, BW, BH)
    for x in (0, 25, 50, 75, 100, 125, 150, 175, 185):
        u, v = point(x, 0)
        c.line(u, v, u, v - 4)
        label(c, u, v - 16, str(x), 10.7, SLATE, False, "center")
    for y in (0, 25, 50, 75, 100, 115):
        v = y0 + y * S
        c.line(x0 - 4, v, x0, v)
        label(c, x0 - 8, v - 3.7, str(y), 10.7, SLATE, False, "right")
    if bonded and bottom:
        for part in read_csv(ROOT / "mechanical/heatsink-positions.csv"):
            x = float(part["front_X_from_left_mm"])
            y = float(part["Y_from_bottom_mm"])
            u, v = point(x + 7, y - 7)
            c.setStrokeColor(HexColor(INK))
            c.setLineWidth(1.9)
            c.rect(u, v, 14 * S, 14 * S, stroke=1, fill=0)
            c.setStrokeColor(HexColor(WHITE))
            c.setLineWidth(0.8)
            c.rect(u, v, 14 * S, 14 * S, stroke=1, fill=0)
    for ref in SWITCHES:
        if (light_load or bonded) and ref == "U15" and not bottom:
            tag(c, *point(*XY[ref]), ref, -34, 0)
        elif ref == "U19":
            tag(c, *point(*XY[ref]), ref, -side * 37, 9)
        else:
            tag(c, *point(*XY[ref]), ref, side * 17, -26 if ref == "U14" else 17)
    nearest = min(
        [*STAGES, "U12", "Q2", "L5", "L6", "L7", "F1", "R123"],
        key=lambda r: (XY[r][0] - px) ** 2 + (XY[r][1] - py) ** 2,
    )
    tag(
        c,
        *point(px, py),
        f"{nearest} area",
        side * (60 if bonded and nearest == "U18" and not bottom else 43),
        -13 if nearest == "R123" else 18,
        True,
    )
    if not bottom:
        u, v = point(*XY["U12"])
        label(c, u - 7, v + 9, "U12", 11, INK, True, "right")
        for ref in ("U6", "U4", "U17", "U18", "U2", "U3", "U7", "U13", "U1", "U5"):
            if ref == nearest:
                continue
            u, v = point(*XY[ref])
            label(c, u - 8, v - 3, ref, 10.4, INK, True, "right")
    caption = (
        (
            "J1 at right   /   Squares show the four heatsink bases"
            if bonded
            else "J1 at right   /   Switch positions projected through the board"
        )
        if bottom
        else "J1 at left   /   Switches on the top face"
    )
    label(c, x0, 138, caption, 12, SLATE)
    return {
        "face": face,
        "mean_C": round(np.nanmean(field), 3),
        "peak_C": round(np.nanmax(field), 3),
        "x_mm": px,
        "y_mm": py,
    }


def page(c: Canvas, case: str, ambient: int, number: int) -> list[dict]:
    stress = case == "loss"
    row = next(
        r
        for r in read_csv(HERE / "balance.csv")
        if r["case"] == case
        and r["environment"] == "guard"
        and float(r["pitch_mm"]) == 0.5
        and r["spreading"] == "strips"
    )
    name = f"{case}_{ambient}"
    c.bookmarkPage(name)
    c.addOutlineEntry(
        f"{ambient} °C ambient, " + ("extra loss" if stress else "19 V at J1"), name
    )
    label(
        c,
        38,
        589,
        "REV 8    /    TEN-RAIL BREADBOARD SUPPLY                                       THERMAL ANALYSIS",
        12,
        TEAL,
        True,
    )
    label(
        c,
        W - 38,
        589,
        f"STEADY STATE    /    PYTHON MODEL                              {number:02d}",
        11.5,
        SLATE,
        True,
        "right",
    )
    rule(c, 579)
    label(c, 38, 541, f"Board temperature at {ambient} °C ambient", 31, INK, True)
    condition = (
        "17.38 V at J1    /    Extra loss"
        if stress
        else "19 V at J1    /    Nominal input"
    )
    label(c, W - 38, 554, condition, 15, TEAL, True, "right")
    label(
        c,
        W - 38,
        533,
        f"10 loads × 500 mA    /    {float(row['source_W']):.3f} W on board",
        14,
        SLATE,
        False,
        "right",
    )
    records = []
    for x, face in [(61, "front"), (611, "back")]:
        field = np.loadtxt(HERE / f"{case}_{face}_rise.csv", delimiter=",") + ambient
        rec = panel(c, x, face, field)
        records.append(
            dict(
                deck=case,
                ambient_C=ambient,
                **rec,
                **{k: round(ambient + float(row[k]), 3) for k in SWITCHES},
            )
        )
    high = 80 if stress else 65
    bar = colors(np.linspace(25, high, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), 61, 100, 490, 14)
    for deg in range(25, high + 1, 5):
        x = 61 + (deg - 25) * 490 / (high - 25)
        label(c, x, 85, str(deg), 11, INK, deg == 60, "center")
    label(
        c,
        61,
        65,
        "Board surface (°C)     /     5 °C contours     /     X and Y in mm from the front lower left",
        11.3,
        SLATE,
    )
    label(c, 611, 104, "Estimated front switch-pad temperatures", 14, INK, True)
    for i, ref in enumerate(SWITCHES):
        label(c, 611 + 133 * i, 79, ref, 13, TEAL, True)
        label(c, 650 + 133 * i, 78, f"{records[0][ref]:.1f} °C", 17, INK, True)
    rule(c, 51)
    note = (
        "Hypothetical equilibrium with shutdown omitted. A switch may trip first. Do not reproduce this stress case on hardware."
        if stress
        else "The board can run hotter than the switch pads. Verify U5 and U12 with the final guard fitted before assigning a continuous rating."
    )
    label(c, 38, 26, note, 12.3, "#8d351d" if stress else INK, True)
    label(c, W - 38, 26, "185 × 115 mm    /    0.5 mm grid", 11, SLATE, False, "right")
    c.showPage()
    return records


def plan(c: Canvas, detail: bool) -> None:
    """Label physical component locations with pad averages from the full-load case."""
    title = (
        "Input protection and the +12 V converter"
        if detail
        else "Full-load temperatures across the board"
    )
    c.bookmarkPage(title)
    c.addOutlineEntry(title, title)
    label(
        c,
        38,
        588,
        "REV 8    /    COMPONENT SIDE     •     STEADY-STATE MODEL",
        13,
        TEAL,
        True,
    )
    label(
        c,
        W - 38,
        588,
        "19 V AT J1     /     30 °C AIR     /     TEN RAILS AT 500 mA EACH",
        13,
        SLATE,
        True,
        "right",
    )
    rule(c, 578)
    label(c, 38, 541, title, 30, INK, True)
    field = np.loadtxt(HERE / "plugtyp_front_rise.csv", delimiter=",") + 30
    temps = {r["ref"]: float(r["at_30_C"]) for r in read_csv(HERE / "plugtyp_pads.csv")}
    power = {r["ref"]: float(r["plugtyp_mW"]) for r in read_csv(HERE / "sources.csv")}
    scale = 10 if detail else 4
    y_min = 69 if detail else 0
    xmax = 54 if detail else 185
    x0, y0 = 52, 62
    width, height = xmax * scale, 460

    def point(x: float, y: float) -> tuple[float, float]:
        return x0 + x * scale, y0 + (y - y_min) * scale

    c.drawImage(image(field[2 * y_min :, : 2 * xmax]), x0, y0, width, height)
    c.saveState()
    clip = c.beginPath()
    clip.rect(x0, y0, width, height)
    c.clipPath(clip, stroke=0)
    c.setFillColor(HexColor(INK))
    c.setStrokeColor(HexColor(INK))
    c.setFillAlpha(0.17)
    c.setStrokeAlpha(0.36)
    c.setLineWidth(0.6)
    for lands in LANDS.values():
        for _, x, y, w, h, _ in lands:
            u, v = point(x, y)
            c.rect(
                u - w * scale / 2,
                v - h * scale / 2,
                w * scale,
                h * scale,
                stroke=0,
                fill=1,
            )
    for ref, (x, y) in XY.items():
        if ref.startswith("L") and ref[1:].isdigit() and ref not in ["L5", "L6"]:
            u, v = point(x, y)
            c.roundRect(
                u - 5.5 * scale,
                v - 5 * scale,
                11 * scale,
                10 * scale,
                3,
                stroke=1,
                fill=0,
            )
    c.restoreState()
    c.setStrokeColor(HexColor(INK))
    c.setFillColor(HexColor(WHITE))
    c.setLineWidth(0.8)
    c.rect(x0, y0, width, height)
    for x, y in HOLES:
        if x < xmax and y > y_min:
            c.circle(*point(x, y), 1.75 * scale, stroke=1, fill=1)
    for x in (
        [0, 10, 20, 30, 40, 50] if detail else [0, 25, 50, 75, 100, 125, 150, 175, 185]
    ):
        label(c, point(x, 0)[0], 44, str(x), 11, SLATE, False, "center")
    for y in [70, 80, 90, 100, 110, 115] if detail else [0, 25, 50, 75, 100, 115]:
        label(c, 43, point(0, y)[1] - 4, str(y), 11, SLATE, False, "right")
    if detail:
        offsets = {
            "U12": (-35, -53),
            "U14": (32, -38),
            "L5": (-30, 58),
            "L6": (42, 29),
            "U5": (54, -26),
            "U19": (40, 38),
            "Q2": (-40, 54),
            "L7": (-74, 10),
            "U2": (51, -23),
        }
    else:
        offsets = {r: (54, -13) for r in STAGES}
        offsets.update(
            {
                "U12": (-28, 32),
                "U14": (-47, -20),
                "U15": (53, 4),
                "U16": (53, 4),
                "U19": (-52, 18),
                "L7": (-5, -27),
            }
        )
        for j, voltage in enumerate(["15", "12", "9", "5", "3.3"], 2):
            x, y = XY[f"J{j}"]
            label(
                c,
                *point(x - 3, y + 1.6),
                f"J{j}   ±{voltage} V",
                13,
                WHITE,
                True,
                "right",
            )
        label(c, *point(3, 53), "J1   19 V", 12, INK, True)
    for ref, (dx, dy) in offsets.items():
        tag(c, *point(*XY[ref]), f"{ref}   {temps[ref]:.1f}°", dx, dy)
    left = x0 + width + 31

    def line(
        y: float, t: str, size: float = 14, bold: bool = False, color: str = INK
    ) -> None:
        label(c, left, y, t, size, color, bold)

    line(502, "Board surface (°C)", 17, True)
    length = 1075 - left
    bar = colors(np.linspace(30, 65, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), left, 468, length, 16)
    for tick in range(30, 66, 5):
        label(
            c,
            left + length * (tick - 30) / 35,
            451,
            str(tick),
            11,
            SLATE,
            True,
            "center",
        )
    if detail:
        line(410, "Heat generated at each site", 18, True)
        for x, txt in [(left, "Location"), (952, "Loss"), (1104, "Pad estimate")]:
            label(c, x, 377, txt, 14, TEAL, True, "left" if x == left else "right")
        for i, (ref, name) in enumerate(
            [
                ("U12", "Electronic fuse"),
                ("Q2", "Input MOSFET"),
                ("L5", "Common-mode choke"),
                ("L6", "Filter inductor"),
                ("U14", "Input switch"),
                ("U5", "+12 V converter"),
                ("U19", "Converter switch"),
            ]
        ):
            y = 348 - 28 * i
            line(y, f"{ref}     {name}", 14)
            label(c, 952, y, f"{power[ref]:.2f} mW", 14, INK, True, "right")
            label(c, 1104, y, f"{temps[ref]:.1f} °C", 14, INK, True, "right")
        line(
            120,
            "U14 generates very little heat. Most of its temperature rise",
            15,
            True,
        )
        line(98, "comes from heat spreading through the board.", 15, True)
        line(
            64,
            "The input return and converter return are separate copper regions.",
            13,
            False,
            SLATE,
        )
    else:
        for i, (name, value) in enumerate(
            [
                ("Front peak near U5", np.nanmax(field)),
                ("Average across the front", np.nanmean(field)),
                (
                    "Rear peak near U12",
                    np.nanmax(np.loadtxt(HERE / "plugtyp_back_rise.csv", delimiter=","))
                    + 30,
                ),
            ]
        ):
            line(411 - i * 66, name, 15, True, TEAL)
            line(382 - i * 66, f"{value:.1f} °C", 25, True)
        line(207, "Four thermal switches", 17, True)
        for i, r in enumerate(SWITCHES):
            line(180 - 23 * i, f"{r}      {temps[r]:.1f} °C", 15, True, SLATE)
        line(69, "Nominal trip at the switch die    60 °C", 14, True)
    label(
        c,
        52,
        15,
        "Axes in mm from the lower left. Tags give estimated solder-pad averages in °C. Component interiors can run hotter.",
        13,
        SLATE,
    )
    c.showPage()


def compare(c: Canvas) -> None:
    """Use a common scale to compare the existing PCB with hypothetical cooling."""
    c.bookmarkPage("comparison")
    c.addOutlineEntry("Cooling assumptions at 30 °C", "comparison")
    label(
        c,
        38,
        587,
        "REV 8    /    COOLING STUDY     •     COMPONENT SIDE",
        13,
        TEAL,
        True,
    )
    label(
        c,
        W - 38,
        587,
        "19 V AT J1     /     30 °C AIR     /     TEN RAILS AT 500 mA EACH",
        13,
        SLATE,
        True,
        "right",
    )
    rule(c, 578)
    label(c, 38, 538, "How much does cooling U12 help?", 30, INK, True)
    rows = read_csv(HERE / "cooling.csv")
    specs = [
        (
            "REV8 as drawn",
            "plugtyp",
            "none",
            "Assumed front / rear cooling of 5 / 6 W/(m²·K)",
        ),
        (
            "Heatsink behind U12",
            "sink_U12",
            "U12",
            "12 × 12 mm contact area at 60 K/W to air",
        ),
        (
            "Airflow over both faces",
            "air_30",
            "air",
            "Uniform 30 W/(m²·K) on each face",
        ),
    ]
    for i, (title, stem, env, caption) in enumerate(specs):
        r = next(
            q
            for q in rows
            if q["case"] == "plugtyp"
            and q["environment"] == env
            and (env != "air" or q["front_h"] == "30")
        )
        field = np.loadtxt(HERE / f"{stem}_front_rise.csv", delimiter=",") + 30
        assert abs(np.nanmax(field) - float(r["hottest_at_30_C"])) < 0.001
        x = 38 + 366 * i
        label(c, x, 494, title, 19, INK, True)
        label(c, x, 473, caption, 12.5, SLATE)
        scale = 1.85
        c.drawImage(image(field), x, 242, 185 * scale, 115 * scale)
        c.setStrokeColor(HexColor(INK))
        c.setLineWidth(0.7)
        c.rect(x, 242, 185 * scale, 115 * scale)
        for a, b in HOLES:
            c.setFillColor(HexColor(WHITE))
            c.circle(x + a * scale, 242 + b * scale, 1.75 * scale, fill=1, stroke=1)
        for ref in ["U12", "U5", "U18"]:
            a, b = XY[ref]
            u, v = x + a * scale, 242 + b * scale
            tag(
                c,
                u,
                v,
                ref,
                (-11 if ref == "U12" else 28),
                (-23 if ref == "U12" else 12),
            )
        for j, (text, key) in enumerate(
            [
                ("Front peak", "front_peak_K"),
                ("U12 pad", "U12"),
                ("Front mean", "front_mean_K"),
            ]
        ):
            y = 211 - 30 * j
            label(c, x, y, text, 16, TEAL if not j else SLATE, True)
            temp = 30 + float(r[key])
            label(c, x + 340, y, f"{temp:.1f} °C", 19, INK, True, "right")
    rule(c, 126)
    bar = colors(np.linspace(30, 65, 1024)[None, :])
    c.drawImage(ImageReader(Image.fromarray(bar)), 38, 85, 459, 16)
    for tick in range(30, 66, 5):
        label(c, 38 + 459 * (tick - 30) / 35, 66, str(tick), 11, SLATE, True, "center")
    label(
        c,
        38,
        35,
        "Estimated board surface (°C)     /     Same scale in all views",
        14,
        SLATE,
        True,
    )
    label(
        c,
        550,
        91,
        "The rear sink lowers U12 by 5.3 °C. The peak moves near U18.",
        16,
        INK,
        True,
    )
    label(
        c,
        550,
        65,
        "Only the airflow example meets the 45 °C target at nominal loss.",
        15,
        INK,
    )
    label(
        c,
        550,
        38,
        "Both options require physical testing. Neither is fitted to REV8.",
        14,
        SLATE,
    )
    c.showPage()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    file_path = OUT / "REV8-temperature-maps.pdf"
    canvas = Canvas(str(file_path), pagesize=(W, H))
    canvas.setTitle("REV8 board temperatures with ten simultaneous 500 mA loads")
    rows = []
    for i, (case, ambient) in enumerate(FIGURES, 1):
        rows.extend(page(canvas, case, ambient, i))
    plan(canvas, False)
    plan(canvas, True)
    compare(canvas)
    canvas.save()
    print(f"Saved {file_path}")
    save_csv(OUT / "surface-temperatures.csv", rows)
    names = [f"{case}-{ambient}C" for case, ambient in FIGURES] + [
        "full-board-30C",
        "input-detail-30C",
        "cooling-comparison-30C",
    ]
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
