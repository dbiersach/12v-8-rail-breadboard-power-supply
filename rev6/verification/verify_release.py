#!/usr/bin/env python3
"""Check the Rev 6 KiCad 10 exports, component mappings and fabrication archive."""

import csv
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def one(pattern: str) -> Path:
    """Require a unique release file for each pattern."""
    matches = list(ROOT.glob(pattern))
    if len(matches) != 1:
        raise ValueError(f"{pattern} matches {len(matches)} files")
    return matches[0]


def read(pattern: str) -> str:
    """Read an export relative to the Rev 6 folder."""
    return one(pattern).read_text(encoding="utf-8-sig")


def rows(pattern: str) -> list[dict[str, str]]:
    """Read a BOM or placement file."""
    return list(csv.DictReader(read(pattern).splitlines()))


def blocks(text: str, key: str, depth: int) -> list[str]:
    """Select blocks at an indentation level in KiCad 10's formatted exports."""
    indent = "\t" * depth
    pattern = rf"^{indent}\({key}(?=\s).*?^{indent}\)\n"
    return re.findall(pattern, text, re.MULTILINE | re.DOTALL)


def field(text: str, key: str) -> str:
    """Return a quoted field or the first unquoted line of a property."""
    match = re.search(r"\(" + key + r'\s+(?:"([^"]*)"|([^\n)]*))', text)
    return (match[1] or match[2] or "") if match else ""


def numbers(text: str, key: str) -> list[float]:
    """Read a sequence of coordinates or dimensions."""
    return [float(value) for value in field(text, key).split()]


def check(condition: bool, description: str) -> None:
    """Report a successful test or stop at the first mismatch."""
    if not condition:
        raise ValueError(description)
    print("PASS", description)


def verify_parts(footprints: dict[str, str]) -> None:
    """Compare fitted parts, centers and rotations across both placement conventions."""
    bom = rows("jlcpcb/*bom.csv")
    placement = rows("jlcpcb/*cpl.csv")
    cpl = {item["Designator"]: item for item in placement}
    raw = {item["Ref"]: item for item in rows("verification/placement-kicad.csv")}
    fitted = {ref for ref, fp in footprints.items()
              if not {"dnp", "board_only"}.intersection(field(fp, "attr").split())}
    references = [ref for row in bom for ref in row["Designator"].split(",")]
    check(len(fitted) == len(references) == len(placement) == 158
          and set(references) == fitted == set(raw) == set(cpl),
          "158 fitted references agree in the board, BOM, KiCad placements and CPL")
    check(len(bom) == len({row["LCSC Part #"] for row in bom}) == 56,
          "56 distinct sourcing codes")
    for row in bom:
        refs = row["Designator"].split(",")
        if int(row["Quantity"]) != len(refs) or not row["Manufacturer Part"]:
            raise ValueError(row)
        for ref in refs:
            fp = footprints[ref]
            if (field(fp, 'property "Value"') != row["Comment"]
                    or field(fp, 'property "LCSC"') != row["LCSC Part #"]
                    or field(fp, "footprint").split(":")[-1] != row["Footprint"]):
                raise ValueError(f"BOM mismatch for {ref}")
    print("PASS All values, LCSC fields, footprint names and quantities match")
    damping = next(row for row in bom if row["Designator"] == "R56")
    check(damping["Manufacturer Part"] == "SR1206JR-7T1R5L"
          and damping["LCSC Part #"] == "C7084861"
          and damping["Comment"] == "1.5R 5%"
          and damping["Footprint"] == "R_1206_3216Metric"
          and raw["R56"]["Val"] == damping["Comment"],
          "R56 is the YAGEO 1.5 ohm 5% surge resistor on 1206 lands")
    shifts = {"J1": (-3, -2.325), "J2": (0, 10.16),
              "SW1": (0, -2), "U5": (-1.35, 0), "U6": (-1.35, 0)}
    angles = {"J2": -90, "U3": -90}
    angles.update({f"LED{i}": 180 for i in range(1, 8)})
    for ref, item in cpl.items():
        x, y, *angle = numbers(footprints[ref], "at")
        x, y, rotation = x - 30, 102 - y, (angle or [0])[0]
        dx, dy = shifts.get(ref, (0, 0))
        source = raw[ref]
        errors = [x - float(source["PosX"]), y - float(source["PosY"]),
                  x + dx - float(item["Mid X"].removesuffix("mm")),
                  y + dy - float(item["Mid Y"].removesuffix("mm"))]
        if (max(map(abs, errors)) > 0.00051 or source["Side"] != "top"
                or item["Layer"] != "Top" or (float(source["Rot"]) - rotation) % 360
                or (float(item["Rotation"]) - rotation - angles.get(ref, 0)) % 360):
            raise ValueError(f"Placement mismatch for {ref}")
    print(f"PASS Top placements with {len(shifts)} center shifts and {len(angles)} rotation offsets")
    paste = set(re.findall(r"%TO.C,(.*?)\*%", read("gerbers/*F_Paste*")))
    check(paste == fitted - {"J1", "J2", "SW1"}, "Paste for 155 SMT parts only")


def verify_nets(footprints: dict[str, str]) -> None:
    """Compare every numbered pin with the schematic and Gerber X2 attributes."""
    nets = {}
    for block in blocks(read("*kicad-netlist.net"), "net", 2):
        for ref, pin in re.findall(r'\(ref "(.*?)"\)\s+\(pin "(.*?)"\)', block):
            nets[ref, pin] = field(block, "name")
    pads = {}
    for ref, fp in footprints.items():
        for pad in blocks(fp, "pad", 2):
            pin = field(pad, "pad")
            if pin:
                pads[ref, pin] = field(pad, "net")
                if pads[ref, pin] != nets.get((ref, pin)):
                    raise ValueError(f"Pad mismatch at {ref}.{pin}")
    gerber = {}
    terminal = None
    net = None
    for line in read("gerbers/*F_Cu*").splitlines():
        if line.startswith("%TD"):
            terminal = net = None
        if line.startswith("%TO.P,"):
            terminal = tuple(line[6:].split("*")[0].split(",")[:2])
        if line.startswith("%TO.N,"):
            net = line[6:].split("*")[0]
        if line.endswith("D03*") and terminal and terminal[1]:
            if terminal in gerber and gerber[terminal] != net:
                raise ValueError(f"Conflicting X2 attributes at {terminal}")
            gerber[terminal] = net
    check(len(nets) == 415 and gerber == nets == pads,
          "415 numbered pin assignments agree in the schematic, PCB and front copper")
    expected = {
        "J1": "+12V_IN GND_IN GND_IN",
        "J2": "-15V_OUT -12V_OUT -5V_OUT GND +3V3_OUT +5V_OUT GND +12V_OUT +15V_OUT",
        "SW1": "+12V_FUSED DIVTOP NC",
        "F1": "+12V_IN +12V_FUSED",
        "U12": "U12_UV U12_OV NC NC +12V_FUSED +12V_SW U12_SLEW GND_IN U12_ILM NC",
        "U11": "U11_UV U11_OV NC NC +5V_FLT +5V_OUT U11_SLEW GND U11_ILM NC",
        "R52": "DIVTOP U12_UV", "R53": "U12_UV U12_OV", "R54": "U12_OV GND_IN",
        "R55": "U12_ILM GND_IN", "R56": "+12V_FUSED DAMP", "C70": "DAMP GND_IN",
        "C69": "U12_SLEW GND_IN", "C71": "U7_EN -5V_PRE", "C72": "U4_EN -15V_PRE",
        "D2": "+12V_FUSED GND_IN", "D15": "+12V_SW GND_IN", "C61": "+12V_FUSED GND_IN",
        "C64": "+12V_SW GND_IN", "C33": "GND -15V_PRE", "C47": "GND -5V_PRE",
        "L5": "+12V_LC GND_IN GND +12V_BUS", "L6": "+12V_SW +12V_LC",
        "TP1": "+12V_FUSED", "TP2": "GND_IN", "TP3": "+12V_BUS", "TP4": "GND",
        "TP5": "+15V_PRE", "TP6": "+15V_SW",
    }
    for ref, names in expected.items():
        for index, name in enumerate(names.split(), 1):
            value = nets[ref, str(index)]
            if ("NC" if value.startswith("unconnected-") else value) != name:
                raise ValueError(f"Unexpected net at {ref}.{index}")
    check({pin for pin, name in nets.items() if name == "+12V_SW"} ==
          {("C52", "1"), ("C53", "1"), ("C64", "1"), ("L6", "1"), ("D15", "1"), ("U12", "6")},
          "U12 feeds the switched capacitors and filter without a parallel DC path")
    check(nets["U4", "3"] == "U4_EN" and nets["U7", "3"] == "U7_EN"
          and nets["U4", "9"] == "-15V_PRE" and nets["U7", "9"] == "-5V_PRE"
          and nets["U3", "17"] == "GND", "Enable networks and exposed pad references")
    print("PASS Jack, switch, eFuses, input network, nine J2 contacts and six test pads")


def verify_efuse(ref: str, fp: str) -> None:
    """Check the RPW0010A land pattern and the split stencil windows."""
    expected = set()
    for sign in (-1, 1):
        for index, y in enumerate([-.7, -.225, .225, .7]):
            number = str(index + 1 if sign < 0 else 10 - index)
            corner = index in (0, 3)
            expected.add((number, sign * .9, y, .6, .3 if corner else .25))
            if corner:
                expected.add((number, sign * .725, .875 if y > 0 else -.875, .25, .65))
        expected.add(("5" if sign < 0 else "6", sign * .25, 0, .3, 2.4))
    shapes = {(field(p, "pad"), *numbers(p, "at")[:2], *numbers(p, "size"))
              for p in blocks(fp, "pad", 2) if field(p, "pad")}
    check(expected == shapes, f"{ref} RPW0010A land centers and dimensions")
    section = read("gerbers/*F_Paste*").split(f"%TO.C,{ref}*%")[1].split("%TD")[0]
    flashes = {(int(x), int(y)) for x, y in re.findall(r"X(\d+)Y(-?\d+)D03", section)}
    x, y = numbers(fp, "at")[:2]
    power = {(round((x + dx) * 1e6), round((-y + dy) * 1e6))
             for dx in (-.25, .25) for dy in (-.63, .63)}
    check(len(flashes) == 16 and power <= flashes, f"{ref} stencil and split power apertures")


def verify_fabrication(board: str) -> None:
    """Check copper, hole types and ZIP contents against the design release."""
    drill = read("gerbers/*-PTH.drl")
    small = drill.split("\nT1\n")[1].split("\nT2\n")[0]
    holes = {(float(x), float(y)) for x, y in re.findall(r"X([\d.]+)Y(-?[\d.]+)", small)}
    expected = {(x, y) for x in (65.8, 67.2) for y in (-72.8,-74,-75.2,-90.8,-92,-93.2)}
    expected.update({(x,y) for x in (72.41,73.59) for y in (-55.41,-56.59)})
    check(holes == expected and "ViaDrill\nT1C0.200" in drill and "(capping yes)" in board
          and "(filling yes)" in board, "16 thermal via centers, 0.20 mm drill and cap settings")
    slots = ["X40.3Y-68.15G85X42.3Y-68.15","X37.8Y-62.5G85X37.8Y-64.5","X43.8Y-62.5G85X43.8Y-64.5"]
    check(drill.count("G85") == 3 and all(s in drill for s in slots), "Three J1 plated slots")
    check(len(re.findall(r"^X[\d.]+Y-?[\d.]+",read("gerbers/*-NPTH.drl"),re.M)) == 4,
          "Four nonplated mounting holes")
    job = json.loads(read("gerbers/*job"))
    spec = job["GeneralSpecs"]
    check(spec["LayerNumber"] == 4 and spec["BoardThickness"] == 1.6 and "ENIG" in spec["Finish"]
          and spec["ProjectId"]["Revision"] == "6"
          and [layer["Thickness"] for layer in job["MaterialStackup"] if layer["Type"] == "Copper"]
          == [.035,.0152,.0152,.035], "Rev 6 four layer stack, thickness and ENIG")
    files = list((ROOT/"gerbers").iterdir())
    with zipfile.ZipFile(one("jlcpcb/*zip")) as archive:
        check(len(archive.namelist()) == len(files) == 13 and archive.testzip() is None
              and all(archive.read(f.name) == f.read_bytes() for f in files),
              "13 ZIP members match the plots, drill files and job file byte for byte")
    check(len(list((ROOT/"jlcpcb").iterdir())) == 3, "Three files in the upload folder")
    report = read("verification/drc.rpt")
    check("Errors 0  Warnings 0" in read("verification/erc.rpt")
          and all(line in report for line in ("Found 0 DRC violations", "Found 0 unconnected pads",
                                              "Found 0 Footprint errors")),
          "Saved ERC, DRC, connectivity and schematic parity reports")


if __name__ == "__main__":
    board = read("kicad/*pcb")
    footprints = {field(fp, 'property "Reference"'): fp for fp in blocks(board, "footprint", 1)}
    check("J3" not in footprints, "J2 is the only output socket")
    verify_parts(footprints)
    verify_nets(footprints)
    for ref in ("U11", "U12"):
        verify_efuse(ref, footprints[ref])
    verify_fabrication(board)
