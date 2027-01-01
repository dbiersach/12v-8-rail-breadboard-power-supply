#!/usr/bin/env -S uv run python
"""Export output copper geometry using KiCad 10 Python."""

import csv
import json
from collections import defaultdict
from pathlib import Path

import pcbnew as p

here = Path(__file__).resolve().parent / "work"
board = here.parent / "rev10-protected.kicad_pcb"


def net(t) -> str:
    return t.GetNetname() or "_"


def pos(t) -> tuple:
    return p.ToMM(t.GetPosition())


here.mkdir(exist_ok=True)
b = p.LoadBoard(str(board))
reports = here.parent / "verification"


def pads(ref: str) -> dict[str, str]:
    """Read the actual footprint pad nets on this board."""
    return {pad.GetNumber(): net(pad) for pad in b.FindFootprintByReference(ref).Pads()}


assert pads("U4")["31"] == "-15V_REG" and pads("U6")["31"] == "-12V_REG"
assert pads("L5") == dict(
    zip("1234", ["+19V_LC", "GND_IN", "GND", "+19V_BUS"], strict=True)
)
for ref, value, ends in [
    ("R112", "10.1k 0.1% SEL", ("U1_FB", "GND")),
    ("R113", "75k 0.1%", ("+5V_REG", "U1_FB")),
    ("R230", "536 0.1%", ("V_ZERO", "SET25")),
    ("R231", "487 0.1%", ("SET25", "SET50")),
    ("R710", "158k 0.1% SEL", ("U2_FB", "GND")),
    ("R711", "1.10k 0.1% SEL", ("U13_FB", "-3V3_REG")),
    ("R117", "5.05k 0.1%", ("U2_FB", "GND")),
    ("R118", "22.6k 0.1%", ("+3V3_REG", "U2_FB")),
    ("R122", "39R 0.1%", ("U13_FB", "-3V3_REG")),
    ("R123", "174R 0.1%", ("GND", "U13_FB")),
]:
    assert b.FindFootprintByReference(ref).GetValue() == value
    assert pads(ref) == dict(zip("12", ends, strict=True))
assert pads("Q556")["1"] == "QUALIFIED" and pads("R668")["1"] == "QUALIFIED"
for pin, n in enumerate(
    (
        "PASS",
        "AUX5",
        "BEAT",
        "AUX5",
        "FRESH",
        None,
        "GND_IN",
        None,
        "QUALIFIED",
        "AUX5",
        "BEAT",
        "FRESH",
        "PASS",
        "AUX5",
    ),
    1,
):
    if n:
        assert pads("U604")[str(pin)] == n
counter = pads("U601")
drivers = pads("U602")
for j, (out, gate, drive) in enumerate(
    [(3, 1, 2), (4, 3, 4), (10, 5, 6), (5, 9, 8), (9, 11, 10)], 7
):
    assert counter[str(out)] == pads("U603")[str(gate)] == f"T{j}"
    assert pads("U603")[str(drive)] == f"EN{j}"
    assert pads("J7")[str(j - 6)] == f"RET{j}"
    assert pads(f"Q{640 + j}") == {"1": f"RG{j}", "2": "GND", "3": f"RET{j}"}
    assert pads(f"Q{650 + j}") == {"1": f"RET{j}", "2": "GND_IN", "3": "SAFE"}
    assert pads(f"R{692 + 2 * (j - 7)}") == {"1": f"EN{j}", "2": f"RG{j}"}
    assert pads(f"R{693 + 2 * (j - 7)}") == {"1": "AUX5", "2": f"RET{j}"}
assert counter["12"] == "BEAT" and counter["14"] == drivers["2"] == "SCAN"
assert counter["13"] == counter["15"] == "GND_IN"
assert pads("Q631") == {"1": "PULSE", "2": "GND_IN", "3": "TIMEOUT"}
assert pads("Q632") == {"1": "TIMEOUT", "2": "GND_IN", "3": "READY"}
for j, (positive, negative) in enumerate([(1, 8), (2, 7), (9, 10), (3, 6), (4, 5)], 2):
    assert pads(f"J{j}") == dict(
        zip(
            "1234",
            [f"LOAD{negative}", f"RET{j}", f"LOAD{positive}", f"PILOT{j}"],
            strict=True,
        )
    )
    assert pads(f"Q{610 + j}") == {"1": f"RG{j}", "2": "GND", "3": f"RET{j}"}
    assert pads(f"Q{620 + j}") == {"1": f"RET{j}", "2": "GND_IN", "3": "SAFE"}
    out, gate, drive = [(2, 3, 4), (7, 5, 6), (1, 9, 8), (6, 11, 10), (11, 13, 12)][
        j - 2
    ]
    assert counter[str(out)] == drivers[str(gate)] == f"T{j}"
    assert drivers[str(drive)] == f"EN{j}"
    assert pads(f"R{679 + 2 * (j - 2)}") == {"1": f"EN{j}", "2": f"RG{j}"}
    assert pads(f"R{680 + 2 * (j - 2)}") == {"1": "AUX5", "2": f"RET{j}"}
    for i in (positive, negative):
        load = f"LOAD{i}"
        hi, lo = (load, "GND") if i == positive else ("GND", load)
        assert pads(f"D{400 + i}") == {"1": hi, "2": lo}
        amp = pads(f"U{[20, 21, 22, 23, 24, 25, 26, 27, 51, 52][i - 1]}")
        rail = pads(f"R{199 + i}")
        assert (amp["8"], amp["1"]) == (
            (rail["1"], rail["2"]) if i == positive else (rail["2"], rail["1"])
        )
        assert amp["6"] == "MON_3V6" and amp["2"] == (
            "GND_IN" if i == positive else rail["1"]
        )
        assert amp["5"] == f"WIDE{i}"
        u = 506 + (j - 2) * 11 + (0 if i == positive else 5)
        assert pads(f"U{u}") == dict(
            zip("123456", [f"DOUT{i}", lo, f"REF{i}", f"DIV{i}", lo, hi], strict=True)
        )
        q = 503 + (j - 2) * 10 + (0 if i == positive else 5)
        for pair in [q] + {4: [601, 603], 5: [605]}.get(i, []):
            for offset, drain in enumerate([rail["2"], load]):
                assert pads(f"Q{pair + offset}") == {
                    "1": f"PASS{i}",
                    "2": f"CS{i}",
                    "3": drain,
                }
with (reports / "mechanical.csv").open("w", newline="") as stream:
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(
        [
            "reference",
            "front_x_left_mm",
            "front_y_bottom_mm",
            "rear_x_left_mm",
            "rear_y_top_mm",
            "site",
        ]
    )
    for ref in [f"HS{i}" for i in range(1, 17)] + [
        "H1",
        "H2",
        "H3",
        "H4",
        "MH1",
        "MH2",
    ]:
        part = b.FindFootprintByReference(ref)
        x, y = pos(part)
        if ref.startswith("HS"):
            i = int(ref[2:]) - 1
            assert (x, y) == (139.5 - 22.5 * (i % 4), 43.5 + 22.5 * (i // 4))
            # Model offsets use the top surface as the origin
            assert part.GetLayer() == p.F_Cu
            assert all(t.GetLayer() == p.B_Fab for t in part.GraphicalItems())
            assert len(part.Models()) == 27
            assert all(m.m_Offset.z <= -1.85 for m in part.Models())
            site = "14 x 14 x 10 mm sink with 0.25 mm insulating bond"
        else:
            site = "M3 insulated support"
        out.writerow([ref, x - 30, 133 - y, 395 - x, y - 18, site])

allnets = defaultdict(list)
for t in b.GetTracks():
    n = net(t)
    if not (n.startswith(("LOAD", "CS", "RET")) or "_J" in n):
        continue
    via = t.GetClass() == "PCB_VIA"
    allnets[n].append(
        [
            t.GetLayerName(),
            *p.ToMM(t.GetStart()),
            *p.ToMM(t.GetEnd()),
            p.ToMM(t.GetWidth()) if not via else -p.ToMM(t.GetDrillValue()),
        ]
    )
for f in b.GetFootprints():
    for t in f.Pads():
        if net(t) in allnets:
            allnets[net(t)].append(
                [
                    f.GetReference() + "." + t.GetNumber(),
                    *pos(t),
                    *p.ToMM(t.GetBoundingBox().GetSize()),
                ]
            )
(here / "geometry.json").write_text(json.dumps(allnets))
