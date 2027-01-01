#!/usr/bin/env -S uv run python
"""Export a matched KiCad engineering set. Reject open or mismatched nets."""

import csv
import subprocess
import sys
import xml.etree.ElementTree as et
import zipfile
from collections import defaultdict
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
NAME = "rev10-protected"
LAYOUT = HERE / f"{NAME}.kicad_pcb"
SCHEMATIC = HERE / f"{NAME}.kicad_sch"
BUILD = HERE / "work"
FAB = HERE / "gerbers"
CHECK = HERE / "verification"
K = Path(sys.argv[1]).resolve()


def cli(*args: str | Path) -> None:
    """Run KiCad with explicit paths and fail on command errors."""
    subprocess.run([K, *args], check=True, cwd=HERE)


def parts() -> None:
    """Join the physical placement and schematic parts without assuming sourcing."""
    tree = et.parse(BUILD / "full.xml")
    refs = {}
    for c in tree.findall(".//components/comp"):
        ref = c.attrib["ref"]
        refs[ref] = (
            c.findtext("value"),
            c.findtext("footprint"),
            c.findtext("./fields/field[@name='LCSC']") or "",
        )
    old = {}
    with next((HERE.parents[1] / "jlcpcb").glob("*bom.csv")).open(
        encoding="utf-8-sig"
    ) as f:
        for row in csv.DictReader(f):
            old[row["LCSC Part #"]] = row["Manufacturer Part"]
    # Supplier catalog candidates supplement the part codes in the schematic
    candidates = {
        "AO3400A": "C20917",
        "AO3401A": "C15127",
        "100n": "C14663",
        "1k": "C21190",
        "22k": "C31850",
        "4.7k": "C23162",
        "4.7n": "C1621",
        "220n": "C64705",
        "1n": "C1588",
        "10n": "C57112",
        "10u 50V": "C13585",
        "B4B-XH-A": "C41422491",
        "SN74HC14PWR": "C6821",
        "MMBT3904": "C20526",
        "MMBT3906": "C2992090",
        "1N4148W": "C81598",
        "BZT52C8V2": "C7305282",
        "2N7002": "C8545",
        "100k": "C25803",
        "10k": "C25804",
        "0": "C21189",
        "330": "C23138",
        "47k": "C25819",
        "470": "C23179",
        "33k": "C4216",
        "100p": "C14858",
        "150k": "C22807",
        "470k": "C23178",
    }
    with (CHECK / "catalog.csv").open(encoding="utf-8") as stream:
        names = {r["code"]: r["catalog_name"] for r in csv.DictReader(stream)}
    groups = defaultdict(list)
    with (CHECK / "placement.csv").open() as f:
        for row in csv.DictReader(f):
            ref = row["Ref"]
            if ref.startswith(("TP", "MH", "H")):
                continue
            value, fp, code = refs[ref]
            code = code or candidates.get(value, "")
            mpn = old.get(code, value if ref[0] in "UDQJ" else names.get(code, ""))
            if ref == "R117":
                mpn = "CPF0603B5K05E1"
            elif ref == "R123":
                code, mpn = "C861164", "RT0603BRD07174RL"
            elif ref == "R710":
                mpn = "RT0603BRD07158KL"
            elif ref == "R711":
                mpn = "RT0603BRD071K1L"
            groups[value, fp, code, mpn].append(ref)
    with (CHECK / "parts.csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            ["Value", "Footprint", "Catalog", "MPN candidate", "Qty", "References"]
        )
        for key, ids in sorted(groups.items()):
            out.writerow([*key, len(ids), ",".join(ids)])
    print(f"Saved {CHECK / 'parts.csv'}")


def main() -> None:
    """Check all layers, plated holes and bottom-side mechanical placements."""
    for folder in (BUILD, FAB, CHECK):
        folder.mkdir(exist_ok=True)
    cli("sch", "erc", "--exit-code-violations", "-o", CHECK / "erc.rpt", SCHEMATIC)
    cli(
        "pcb",
        "drc",
        "--exit-code-violations",
        "--refill-zones",
        "--save-board",
        "--schematic-parity",
        "-o",
        CHECK / "drc.rpt",
        LAYOUT,
    )
    cli(
        "sch",
        "export",
        "netlist",
        "--format",
        "kicadxml",
        "-o",
        BUILD / "full.xml",
        SCHEMATIC,
    )
    cli("sch", "export", "pdf", "-o", HERE / f"{NAME}.pdf", SCHEMATIC)
    copper = "F.Cu,In1.Cu,In2.Cu,In3.Cu,In4.Cu,B.Cu"
    layers = copper + ",F.Paste,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts"
    cli(
        "pcb",
        "export",
        "gerbers",
        "--no-protel-ext",
        "-l",
        layers,
        "--subtract-soldermask",
        "-o",
        str(FAB) + "/",
        LAYOUT,
    )
    cli(
        "pcb", "export", "drill", "--excellon-separate-th", "-o", str(FAB) + "/", LAYOUT
    )
    cli("pcb", "export", "ipcd356", "-o", CHECK / f"{NAME}-d356.net", LAYOUT)
    cli(
        "pcb",
        "export",
        "pos",
        "--format",
        "csv",
        "--units",
        "mm",
        "--use-drill-file-origin",
        "--exclude-dnp",
        "-o",
        CHECK / "placement.csv",
        LAYOUT,
    )
    cli(
        "pcb",
        "export",
        "pdf",
        "--mode-multipage",
        "-l",
        layers,
        "-o",
        HERE / "layers.pdf",
        LAYOUT,
    )
    parts()
    files = sorted(
        f for f in FAB.glob(NAME + "*") if f.suffix in (".gbr", ".drl", ".gbrjob")
    )
    assert len(files) == 15 and len(list(FAB.glob("*.drl"))) == 2
    archive = HERE / "HOLD-engineering-only.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None and all(
            z.read(f.name) == f.read_bytes() for f in files
        )
    print(f"Saved {archive}", flush=True)
    for side in ("bottom", "top"):
        tmp = BUILD / "render.png"
        cli(
            "pcb",
            "render",
            "--width",
            "2300",
            "--height",
            "1160",
            "--zoom",
            "1.57",
            "--side",
            side,
            "--background",
            "opaque",
            "--rotate",
            "22,0,-6",
            "--perspective",
            "-o",
            tmp,
            LAYOUT,
        )
        data = tmp.read_bytes()
        assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
        path = HERE / f"{side}.png"
        path.write_bytes(data)
        with Image.open(path) as im:
            im.load()
        print(f"Saved {path}")
    cli(
        "pcb",
        "export",
        "step",
        "--subst-models",
        "--no-dnp",
        "-f",
        "-o",
        HERE / f"{NAME}.step",
        LAYOUT,
    )
    assert b"hs-pin" in (HERE / f"{NAME}.step").read_bytes()


if __name__ == "__main__":
    main()
