#!/usr/bin/env -S uv run python
"""Generate the Rev 10 rear array assembly study from the electrical board."""

import csv
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
ORIGINAL = HERE.parents[1] / "kicad"
NAME = "rev10-rear-array"
BOARD = WORK / f"{NAME}.kicad_pcb"


def cli(*args: str | Path) -> None:
    """Run the specified KiCad 10 CLI and publish any diagnostic."""
    subprocess.run([str(Path(sys.argv[1]).resolve()), *args], cwd=WORK, check=True)


def model(part: str, x: float, y: float, z: float) -> str:
    """Return a model offset relative to the board's top plane."""
    return f'\n\t\t(model "\u0024{{KIPRJMOD}}/Rail6.3dshapes/hs-{part}.step" (offset (xyz {x} {y} {z})) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))'


def generate() -> None:
    """Place the insulated aluminum bases, with the rear legend outside the bonds."""
    WORK.mkdir(exist_ok=True)
    for filename in ["fp-lib-table", "sym-lib-table", "rail8.kicad_sym"]:
        shutil.copyfile(ORIGINAL / filename, WORK / filename)
    for extension in ("kicad_sch", "kicad_pro"):
        shutil.copyfile(
            next(ORIGINAL.glob(f"*.{extension}")), WORK / f"{NAME}.{extension}"
        )
    for lib in ("Rail6.pretty", "Rail6.3dshapes"):
        shutil.copytree(ORIGINAL / lib, WORK / lib, dirs_exist_ok=True)
    for item in (HERE / "models").glob("*.step"):
        shutil.copyfile(item, WORK / "Rail6.3dshapes" / item.name)
    pcb = next(ORIGINAL.glob("*.kicad_pcb")).read_text()
    for old, new in (("122 81", "97 31"), ("122 86", "161 31"), ("122 75", "122 25")):
        expr = f'(at {old} 0)\n\t\t(layer "B.SilkS")'
        assert pcb.count(expr) == 1
        pcb = pcb.replace(expr, expr.replace(old, new))
    pcb = pcb.replace(
        "OPEN AIR    /    KEEP BOTH FACES CLEAR", "KEEP FIN CHANNELS OPEN"
    )
    rows = []
    for y in [89.5, 67, 44.5, 22]:
        for x in [109.5, 87, 64.5, 42]:
            ref = f"HS{1 + len(rows)}"
            rows.append([ref, "Bottom", x, y, 185 - x, 115 - y, 14, 10, 0.25])
            block = f'\n\t(footprint "Rail6:HS14" (layer "F.Cu") (at {x + 30} {133 - y}) (property "Reference" "{ref}" (at 0 0) (layer "F.Fab") (hide yes)) (attr board_only exclude_from_pos_files exclude_from_bom)'
            block += '\n\t\t(fp_rect (start -7 -7) (end 7 7) (stroke (width 0.1) (type solid)) (fill none) (layer "B.Fab"))'
            block += model("tape", 0, 0, -1.85) + model("plate", 0, 0, -3.45)
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    block += model("pin", dx * 3.125, dy * 3.125, -11.85)
            if ref == "HS1":
                module = (
                    block.strip()
                    .replace("Rail6:HS14", "HS14")
                    .replace(f"(at {x + 30} {133 - y})", "")
                    .replace('"HS1"', '"REF**"')
                )
                (WORK / "Rail6.pretty/HS14.kicad_mod").write_text(module + "\n)\n")
            pcb = pcb.rstrip()[:-1] + block + "\n\t)\n)\n"
    assert pcb.count("hs-pin.step") == 400
    BOARD.write_text(pcb, encoding="utf-8")
    with (HERE / "locations.csv").open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(
            [
                "ID",
                "face",
                "front_x_left_mm",
                "front_y_bottom_mm",
                "rear_x_left_mm",
                "rear_y_top_mm",
                "square_mm",
                "height_mm",
                "bond_mm",
            ]
        )
        out.writerows(rows)
    print(f"Saved {BOARD}")


def export() -> None:
    """Check geometry and save the mechanical STEP file and underside view."""
    cli(
        "sch",
        "erc",
        "--exit-code-violations",
        "-o",
        WORK / "erc.rpt",
        BOARD.with_suffix(".kicad_sch"),
    )
    cli(
        "pcb",
        "drc",
        "--refill-zones",
        "--save-board",
        "--schematic-parity",
        "--exit-code-violations",
        "-o",
        WORK / "drc.rpt",
        BOARD,
    )
    cli(
        "pcb",
        "export",
        "gerbers",
        "--layers",
        "B.Silkscreen",
        "-o",
        WORK / "legend",
        BOARD,
    )
    step = HERE / f"{NAME}.step"
    cli("pcb", "export", "step", "--subst-models", "--no-dnp", "-f", "-o", step, BOARD)
    data = step.read_bytes()
    assert b"hs-pin" in data and data.rstrip().endswith(b"END-ISO-10303-21;")
    print(f"Saved {step}")
    temp = WORK / "view.png"
    cli(
        "pcb",
        "render",
        "--width",
        "1900",
        "--height",
        "1240",
        "--zoom",
        "1.04",
        "--side",
        "bottom",
        "--background",
        "opaque",
        "--rotate",
        "32,0,-14",
        "--perspective",
        "-o",
        temp,
        BOARD,
    )
    data = temp.read_bytes()
    assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    path = HERE / f"{NAME}.png"
    path.write_bytes(data)
    with Image.open(path) as result:
        assert result.format == "PNG"
        result.load()
    print(f"Saved {path}")


if __name__ == "__main__":
    generate()
    export()
