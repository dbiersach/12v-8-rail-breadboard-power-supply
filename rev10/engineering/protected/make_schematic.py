#!/usr/bin/env -S uv run python
"""Build the Rev 10 engineering schematic for the protected output path."""

import re
import shutil
import subprocess
import sys
import uuid
from pathlib import Path

from output_stage import populate

HERE = Path(__file__).resolve().parent
BOARD = HERE.parents[1]
BASE = BOARD / "kicad"
PROJECT = "rev10-protected"
DRAWING = HERE / f"{PROJECT}.kicad_sch"
WORK = HERE / "work"
source = next(BASE.glob("*.kicad_sch")).read_text(encoding="utf8")
sheet = re.search(r'\(uuid "([^"]+)"', source)[1]
symbols = {}
parts = []
expected = {}
sequence = 0


def uid() -> str:
    """Keep schematic object identifiers stable between exports."""
    global sequence
    sequence += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"rev10/protected/{sequence}"))


def text_at(x: float, y: float, label: str, size: float = 2) -> None:
    """Place a heading or an engineering constraint."""
    parts.append(
        f'\t(text "{label}" (exclude_from_sim no) (at {x} {y} 0) (effects (font (size {size} {size}) (bold yes)) (justify left bottom)) (uuid "{uid()}"))'
    )


def add(
    ref: str,
    kind: str,
    value: str,
    x: float,
    y: float,
    pins: str,
    nets: list,
    fp: str = "",
    lcsc: str = "",
    url: str = "",
) -> str:
    """Draw a labeled pin diagram with global connection labels."""
    x, y = round(round(x / 1.27) * 1.27, 3), round(round(y / 1.27) * 1.27, 3)
    names = pins.split()
    assert len(nets) == len(names)
    n = (len(names) + 1) // 2
    width = 8.89 if n <= 4 else 13.97
    height = 1.27 * (n + 1)
    labels = []
    ports = []
    pin_ids = []
    prefix = re.match("[A-Z]+", ref)[0]
    flags = "no" if prefix == "X" else "yes"
    for i, (name, net) in enumerate(zip(names, nets, strict=True)):
        left = i < n
        sign = -1 if left else 1
        py = round(((n - 1) / 2 - (i % n)) * 2.54, 3)
        px = sign * (width + 2.54)
        angle = 0 if left else 180
        pin_ids.append(f'(pin "{i + 1}" (uuid "{uid()}"))')
        ports.append(
            f'(pin passive line (at {px} {py} {angle}) (length 2.54) (name "{name}" (effects (font (size 1 1)))) (number "{i + 1}" (effects (font (size 1 1)))))'
        )
        sx, sy = round(x + px, 3), round(y - py, 3)
        if net is None:
            labels.append(f'(no_connect (at {sx} {sy}) (uuid "{uid()}"))')
            continue
        expected[ref, str(i + 1)] = net
        end = round(sx + sign * 2.54, 3)
        justify = "right" if left else "left"
        labels.append(
            f'(wire (pts (xy {sx} {sy}) (xy {end} {sy})) (stroke (width 0) (type default)) (uuid "{uid()}"))'
        )
        labels.append(
            f'(global_label "{net}" (shape passive) (at {end} {sy} {180 - angle}) (effects (font (size 1 1)) (justify {justify})) (uuid "{uid()}"))'
        )
    attributes = f"(exclude_from_sim no) (in_bom {flags}) (on_board {flags})"
    sym = f'''(symbol "{kind}" (pin_names (offset 0.6)) {attributes}
    (property "Reference" "{prefix}" (at 0 {height + 4} 0) (effects (font (size 1 1))))
    (property "Value" "{kind}" (at 0 {height + 2} 0) (effects (font (size 1 1))))
    (symbol "{kind}_0_1" (rectangle (start {-width} {height}) (end {width} {-height}) (stroke (width .25) (type default)) (fill (type background))))
    (symbol "{kind}_1_1" {" ".join(ports)}))'''
    if kind in symbols:
        assert symbols[kind] == sym
    symbols[kind] = sym
    properties = []
    for idx, (key, val) in enumerate(
        [
            ("Reference", ref),
            ("Value", value),
            ("Footprint", fp),
            ("Datasheet", url),
            ("LCSC", lcsc),
        ]
    ):
        yy = round(y - height - 3.7 + idx * 1.65, 3)
        hidden = "(hide yes)" if idx >= 2 else ""
        properties.append(
            f'(property "{key}" "{val}" (at {x} {yy} 0) (effects (font (size 1.1 1.1)) {hidden}))'
        )
    return (
        f'''
    (symbol (lib_id "Protection:{kind}") (at {x} {y} 0) (unit 1) {attributes} (dnp no)
    (uuid "{uid()}") {" ".join(properties)} {" ".join(pin_ids)}
    (instances (project "{PROJECT}" (path "/{sheet}" (reference "{ref}") (unit 1)))))
    '''
        + "\n    ".join(labels)
        + "\n"
    )


def passive(
    ref: str,
    value: str,
    x: float,
    y: float,
    a: str,
    b: str,
    fp: str = "",
    code: str = "",
) -> None:
    """Connect a two-terminal device using pad order."""
    kind = {"C": "Capacitor", "R": "Resistor", "D": "Schottky"}[ref[0]]
    parts.append(
        add(ref, kind, value, x, y, "K A" if ref[0] == "D" else "1 2", [a, b], fp, code)
    )


def generate() -> None:
    """Replace the monitor and reference paths and add all ten protected branches."""
    header, *blocks = source.split("\n\t(symbol\n")
    ending = blocks[-1][blocks[-1].index("\n\t(sheet_instances") :]
    blocks[-1] = blocks[-1].split("\n\t(sheet_instances")[0]
    header = header.replace("1189 1100", "1189 2250").replace(
        "19 V to 10-rail breadboard power supply",
        "Rev 10 protected outputs / engineering prototype",
    )
    header = header.replace("AUX5 divided by 5.02", "3.3 V reference divided by 6.6")
    monitors = [20, 21, 22, 23, 24, 25, 26, 27, 51, 52]
    original = []
    rails = []
    adjusted = {
        "R112": "10.1k",
        "R113": "75k",
        "R117": "5.05k",
        "R118": "22.6k",
        "R123": "174R",
        "R230": "536",
        "R231": "487",
        "R232": "1k",
        "R233": "8.2k",
        "R234": "330",
        "R235": "1M",
        "R252": "56k",
        "R253": "10k",
    }
    for block in blocks:
        ref = re.search(r'property "Reference" "([^"]+)"', block)[1]
        if ref in {"J2", "J3", "J4", "J5", "J6"}:
            continue
        if ref in [f"U{n}" for n in monitors]:
            i = monitors.index(int(ref[1:])) + 1
            pos = re.search(r"\(at ([\d.]+) ([\d.]+) 0\)", block)
            x, y = map(float, pos.groups())
            pins = re.findall(r'global_label "(.*?)"', block)
            assert len(pins) == 6
            old = pins[5]
            rail = pins[4] if pins[1] == "GND_IN" else pins[3]
            rails.append((i, rail, old, pins[1]))
            original.append(
                add(
                    ref,
                    "INA296A4",
                    "INA296A4IDDFR",
                    x,
                    y,
                    "IN- GND REF2 NC OUT VS REF1 IN+",
                    [
                        pins[4],
                        pins[1],
                        "V_ZERO",
                        None,
                        f"WIDE{i}",
                        "MON_3V6",
                        "V_ZERO",
                        pins[3],
                    ],
                    "Package_TO_SOT_SMD:Texas_DDF0008A_SOT-8_1.6x2.9mm_P0.65mm",
                    "C20345449",
                    "https://www.ti.com/lit/ds/symlink/ina296a.pdf",
                )
            )
            continue
        if ref in [f"C{n}" for n in range(220, 230)]:
            block = block.replace('global_label "AUX5"', 'global_label "MON_3V6"')
        if ref in adjusted:
            block = re.sub(
                r'property "Value" "[^"]*"',
                f'property "Value" "{adjusted[ref]} 0.1%"',
                block,
            )
            for key in ("LCSC", "Datasheet"):
                block = re.sub(
                    rf'property "{key}" "[^"]*"', f'property "{key}" ""', block
                )
            codes = {
                "R112": "C4353204",
                "R113": "C723587",
                "R118": "C861236",
                "R230": "C861466",
                "R231": "C861427",
            }
            if ref == "R112":
                block = block.replace(
                    'property "Value" "10.1k 0.1%"', 'property "Value" "10.1k 0.1% SEL"'
                )
            if ref in codes:
                block = block.replace(
                    'property "LCSC" ""', f'property "LCSC" "{codes[ref]}"'
                )
            if ref in ("R234", "R252"):
                block = block.replace('global_label "AUX5"', 'global_label "PREC_3V3"')
        original.append("\n\t(symbol\n" + block)
    populate(add, text_at, rails, parts)
    header = header.rstrip()
    assert header.endswith(")")
    symbols_text = "\n".join(symbols.values())
    key = "\n\t(lib_symbols\n"
    header = header.replace(
        key,
        key
        + "\n".join(
            s.replace('(symbol "', '(symbol "Protection:', 1) for s in symbols.values()
        )
        + "\n",
        1,
    )
    (HERE / "fp-lib-table").write_text(
        (BASE / "fp-lib-table")
        .read_text()
        .replace("/Rail6.pretty", "/../../kicad/Rail6.pretty")
        .replace("Rev6 local", "Local")
        .rstrip()[:-1]
        + '(lib (name "HS")(type "KiCad")(uri "${KIPRJMOD}/HS.pretty")(options "")(descr "Heatsink"))\n)\n'
    )
    final = (header + "".join(original) + "\n" + "\n".join(parts) + ending).replace(
        '(project "19v-10rail-rev10"', f'(project "{PROJECT}"'
    )
    final = final.replace("AUX5 divided by 5.02", "3.3 V reference divided by 6.6")
    final = final.replace(
        "Component side, pin 3 at top     /     Pin 2 to common GND",
        "Top to bottom     /     4 pilot, 3 positive, 2 return, 1 negative",
    )
    assert "4 pilot, 3 positive, 2 return, 1 negative" in final
    DRAWING.write_text(final, encoding="utf-8")
    (HERE / "Protection.kicad_sym").write_text(
        '(kicad_symbol_lib (version 20231120) (generator "kicad_symbol_editor")\n'
        + symbols_text
        + "\n)\n"
    )
    shutil.copyfile(BASE / "rail8.kicad_sym", HERE / "rail8.kicad_sym")
    table = (
        (BASE / "sym-lib-table").read_text().rstrip()[:-1]
        + ' (lib (name "Protection")(type "KiCad")(uri "\u0024{KIPRJMOD}/Protection.kicad_sym")(options "")(descr "Rev 10 output protection"))\n)\n'
    )
    (HERE / "sym-lib-table").write_text(table)
    shutil.copyfile(next(BASE.glob("*.kicad_pro")), HERE / f"{PROJECT}.kicad_pro")
    print(f"Saved {DRAWING}")


def export() -> None:
    """Check pin connections using the netlist KiCad exports from the new schematic."""
    WORK.mkdir(exist_ok=True)
    kicad = str(Path(sys.argv[1]).resolve())
    path = WORK / "protected.net"
    for args in [
        ["erc", "-o", str(WORK / "erc.rpt")],
        ["export", "netlist", "--format", "kicadxml", "-o", str(WORK / "full.xml")],
        ["export", "netlist", "-o", str(path)],
        ["export", "pdf", "-o", str(HERE / f"{PROJECT}.pdf")],
    ]:
        subprocess.run([kicad, "sch", *args, str(DRAWING)], check=True, cwd=HERE)

    def nets(p: Path) -> dict:
        result = {}
        for piece in p.read_text().split("(net\n")[1:]:
            net = re.search(r'\(name "(.*?)"', piece)[1]
            for ref, pin in re.findall(r'\(ref "(.*?)"\)\s+\(pin "(.*?)"', piece):
                result[ref, pin] = net
        return result

    import xml.etree.ElementTree as et

    actual = nets(path)
    for net in et.parse(WORK / "full.xml").findall(".//nets/net"):
        for node in net.findall("node"):
            actual[node.attrib["ref"], node.attrib["pin"]] = net.attrib["name"]
    prior = nets(next(BOARD.glob("*netlist.net")))
    new_refs = {k[0] for k in expected}
    assert len(prior) > 1100
    for key, net in prior.items():
        r, _p = key
        if r in new_refs:
            continue
        if r in {"R234", "R252"} and net == "AUX5":
            net = "PREC_3V3"
        if r in {f"C{i}" for i in range(220, 230)} and net == "AUX5":
            net = "MON_3V6"
        if not net.startswith("unconnected"):
            expected[key] = net
    errors = [(k, v, actual.get(k)) for k, v in expected.items() if actual.get(k) != v]
    assert not errors, (len(errors), errors[:8])
    unexpected = [
        (key, net)
        for key, net in actual.items()
        if key not in expected and not net.startswith("unconnected")
    ]
    assert not unexpected, unexpected[:8]
    print(f"Verified {len(expected)} connected pins")
    assert "Errors 0  Warnings 0" in (WORK / "erc.rpt").read_text()


if __name__ == "__main__":
    generate()
    export()
