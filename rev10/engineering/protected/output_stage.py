#!/usr/bin/env -S uv run python
"""Populate the Rev 10 power switches, comparators and shutdown latch."""

import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SO = "Package_SO:"
SOT = "Package_TO_SOT_SMD:SOT-23"
QUAD = SO + "TSSOP-14_4.4x5mm_P0.65mm"
OPTO = SO + "SO-4_4.4x3.6mm_P2.54mm"
G = "GND"
B = "GND_IN"
A = "AUX5"
P = "PREC_3V3"
Z = "V_ZERO"
M = "MON_3V6"
SIG = "Diode_SMD:D_SOD-123"
JST = "Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical"
LOC = {}
COUNTS = defaultdict(int)
INDEX = 0


def populate(draw, caption, rails: list, parts: list) -> None:
    """Map signed channel numbers to the five connector rows and control nets."""

    def put(
        ref: str,
        value: str,
        pins: str,
        nets: list,
        fp: str,
        x: float,
        y: float,
        rot=0,
        code="",
        kind="",
        xy=None,
    ):
        global INDEX
        if len(ref) == 1:
            COUNTS[ref] += 1
            ref += str(COUNTS[ref] + 500)
        assert ref not in LOC
        LOC[ref] = [x, y, rot]
        if not kind:
            kind = ref[0] + "_" + str(len(nets))
        if not xy:
            xy = (61 + (INDEX % 14) * 82, 1140 + (INDEX // 14) * 26)
            INDEX += 1
        parts.append(draw(ref, kind, value, *xy, pins, nets, fp, code))
        return ref

    def r(x, y, value, a, b, size="0603", ref="R", rot=0):
        pkg = {"0603": "1608", "1206": "3216", "2512": "6332"}[size]
        return put(
            ref, value, "1 2", [a, b], f"Resistor_SMD:R_{size}_{pkg}Metric", x, y, rot
        )

    def c(x, y, value, a, b, size="0603", ref="C", rot=0):
        pkg = {"0603": "1608", "0805": "2012", "1206": "3216", "1210": "3225"}[size]
        return put(
            ref, value, "1 2", [a, b], f"Capacitor_SMD:C_{size}_{pkg}Metric", x, y, rot
        )

    def diode(x, y, k, a, value="1N4148W", ref="D", fp=SIG, code=""):
        return put(ref, value, "K A", [k, a], fp, x, y, code=code)

    def fet(x, y, gate, source, drain, part="2N7002", rot=0):
        return put(
            "Q", part, "G S D", [gate, source, drain], SOT, x, y, rot, kind="MOS"
        )

    def quad(x, y, channels):
        # Each tuple gives the inverting input, noninverting input and open collector
        (a, b, o), (d, e, p), (f, g, q), (h, i, t) = channels
        put(
            "U",
            "TLV1704AIPWR",
            "O2 O1 V+ 1- 1+ 2- 2+ 3- 3+ 4- 4+ V- O4 O3",
            [p, o, A, a, b, d, e, f, g, h, i, B, t, q],
            QUAD,
            x,
            y,
            code="C181596",
            kind="Quad",
        )
        c(x - 5.4, y, "100n", A, B, rot=90)

    def gate_ic(x, y, mpn, label, nets):
        put("U", mpn, label, nets, QUAD, x, y, kind=mpn)
        c(x - 5.4, y, "100n", A, B, rot=90)

    lookup = {n: (rail, old, local) for n, rail, old, local in rails}
    groups = [(1, 8), (2, 7), (9, 10), (3, 6), (4, 5)]
    caption(
        27,
        1092,
        "REV 10   /   Controlled outputs and shutdown   /   Engineering sample only",
        4,
    )
    caption(
        27,
        1105,
        "Land the five pin 2 returns, five J7 returns and five pilots separately at the guarded socket bar. Select R112, R710 and R711 per unit.",
        2.4,
    )
    caption(
        27,
        1115,
        "U53 sets the trip and ready references. U54 supplies the ten current monitors. Each pass pair shares source and gate.",
        2.4,
    )
    put(
        "U53",
        "REF3433IDBVR",
        "GND_F GND_S EN IN OUT_S OUT_F",
        [B, B, A, A, P, P],
        SOT + "-6",
        218,
        125,
        code="C882722",
        kind="REF3433",
    )
    put(
        "U54",
        "TLV70036DDCR",
        "IN GND EN NC OUT",
        [A, B, A, None, M],
        SOT + "-5",
        218,
        24,
        code="C507267",
        kind="TLV70036",
    )
    c(214.5, 125, "100n", A, B, ref="C400", rot=90)
    c(222, 125, "10u 25V", P, B, "1206", ref="C401", rot=90)
    c(214.5, 24, "1u 25V", A, B, ref="C402", rot=90)
    c(222, 24, "4.7u 25V", M, B, "0805", ref="C403", rot=90)
    for pair, (pos, neg) in enumerate(groups):
        k = pair + 2
        y = 34.5 + 20 * pair
        [15, 12, 9, 5, 3.3][pair]
        pilot = f"PILOT{k}"
        put(
            f"J{k}",
            "B4B-XH-A",
            "NEG RET POS PILOT",
            [f"LOAD{neg}", f"RET{k}", f"LOAD{pos}", pilot],
            JST,
            358,
            y + 3.75,
            90,
            kind="ProtectedPort",
            xy=(57, 120 + pair * 21.59),
        )
        # Pilot continuity and voltage window
        r(336, y - 1, "100k 0.1%", P, f"PICK{k}")
        r(336, y + 1, "10k 0.1%", f"PICK{k}", pilot)
        c(340, y, "100p", f"PICK{k}", B, rot=90)
        diode(
            343,
            y,
            "PICK" + str(k),
            B,
            "BAS70H,115",
            fp="Diode_SMD:D_SOD-123F",
            code="C426766",
        )
        # Use one quad per pair for signed charge checks and reverse shunt detection
        quad(
            231,
            y,
            [
                (Z, f"CHK{pos}", "READY"),
                (f"CHK{neg}", Z, "READY"),
                ("REV_REF", lookup[pos][1], "SAFE"),
                ("REV_REF", lookup[neg][1], "SAFE"),
            ],
        )
        for i, sign in [(pos, 1), (neg, -1)]:
            rail, sense, _local = lookup[i]
            other = lookup[neg if sign == 1 else pos][0]
            cy = y - sign * 5
            mo = [20, 21, 22, 23, 24, 25, 26, 27, 51, 52][i - 1]
            my = 28.45 + [1, 2, 3, 4, 9, 10, 5, 6, 7, 8].index(i) * 9.65
            LOC[f"U{mo}"] = [177.43, my, 180]
            LOC[f"C{219 + i}"] = [181.3, my - 0.55, 0]
            r(176.5, my - 3.05, "1k", f"WIDE{i}", sense, ref=f"R{400 + i}")
            c(176.98, my + 3.05, "5.1n", sense, B, ref=f"C{410 + i}")
            cap = f"CAP{i}"
            out = f"LOAD{i}"
            common = f"CS{i}"
            gate = f"PASS{i}"
            bg = f"BYP{i}"
            pn = "AO3401A" if sign == 1 else "AO3400A"
            # Reservoir with independent bypass
            r(218, cy, "680", rail, cap, "1206", ref=f"R{420 + i}")
            c(222, cy, "10u 50V", cap, G, "1206", ref=f"C{430 + i}")
            r(
                226,
                cy - 1,
                ["2.74M", "2.15M", "1.58M", "845k", "511k"][pair] + " 0.1%"
                if sign == 1
                else ["5.23M", "4.22M", "3.16M", "1.87M", "1.27M"][pair] + " 0.1%",
                cap,
                f"CHK{i}",
            )
            r(
                226,
                cy + 1,
                "100k 0.1%" if sign == 1 else "1M 0.1%",
                f"CHK{i}",
                B if sign == 1 else P,
            )
            fet(231, cy, bg, rail, cap, pn)
            r(235, cy - 1, "470k", rail, bg)
            diode(235, cy + 1, *([rail, bg] if sign == 1 else [bg, rail]), "BZT52C8V2")
            # Forward optical drive and a separate gate discharge path
            for j, (cmd, node, xx) in enumerate(
                [("ARM", bg, 242), ("PASS", gate, 255), ("OFF", f"BASE{i}", 268)]
            ):
                a = f"{cmd}{0 if i <= 5 else 1}L{(i - 1) % 5}"
                b = f"{cmd}{0 if i <= 5 else 1}L{(i - 1) % 5 + 1}"
                drive = f"ISO{cmd}{i}"
                if j == 2:
                    link = [common, drive] if sign == 1 else [drive, common]
                    r(xx + 5.8, cy - 1, "470", drive, node)
                else:
                    link = [drive, other] if sign == 1 else [other, drive]
                    r(xx + 5.8, cy - 1, "150k", drive, node)
                put(
                    "U",
                    "EL357N(B)(TA)-G",
                    "A K E C",
                    [a, b, link[1], link[0]],
                    OPTO,
                    xx,
                    cy,
                    code="C42381015",
                    kind="EL357",
                )
            r(260.8, cy + 1, "470k", common, gate)
            diode(
                247.8,
                cy + 1,
                *([common, gate] if sign == 1 else [gate, common]),
                "BZT52C8V2",
            )
            r(273.8, cy + 1, "47k", gate, f"BASE{i}")
            put(
                "Q",
                "MMBT3904" if sign == 1 else "MMBT3906",
                "B E C",
                [f"BASE{i}", gate, common],
                SOT,
                278,
                cy,
                kind="BJT",
            )
            fet(283, cy, gate, common, rail, pn, 180)
            fet(288, cy, gate, common, out, pn)
            c(
                292,
                cy,
                ["330n", "330n", "270n", "220n", "150n"][pair] + " 50V",
                gate,
                out,
                "0805",
                rot=90,
            )
            # The clamp electronics float on the local load via the two signed nodes
            hi, lo = (out, G) if sign == 1 else (G, out)
            ref, div, dr, sg, load = [
                f"{p}{i}" for p in ("REF", "DIV", "DOUT", "DG", "RD")
            ]
            diode(347, cy, hi, lo, "SS34", f"D{400 + i}", "Diode_SMD:D_SMA", "C8678")
            c(341, cy, "1u 50V", hi, lo, "1206", ref=f"C{450 + i}", rot=90)
            put(
                "U",
                "LM4041AIM3-1.2/NOPB",
                "K A NC",
                [ref, lo, None],
                SOT,
                297,
                cy,
                code="C529559",
                kind="Shunt",
            )
            r(301, cy - 1, ["137k", "107k", "75k", "36k", "20k"][pair], hi, ref)
            r(
                301,
                cy + 1,
                ["232k", "182k", "131k", "64.2k", "35.7k"][pair] + " 0.1%",
                hi,
                div,
            )
            r(305, cy + 1, "20k 0.1%", div, lo)
            put(
                "U",
                "TLV1805DBVR",
                "OUT V- IN- IN+ SD V+",
                [dr, lo, ref, div, lo, hi],
                SOT + "-6",
                309,
                cy,
                kind="TLV1805",
            )
            c(305, cy - 1, "100n", hi, lo)
            r(313, cy - 1, "330", dr, sg)
            diode(313, cy + 1, sg, lo, "BZT52C8V2")
            r(317, cy - 1, "100k", sg, lo)
            fet(321, cy, sg, lo, load, "AO3400A")
            r(328, cy, ["30", "24", "18", "10", "6.8"][pair], hi, load, "2512")
    for j in range(3):
        chans = []
        for p in range(2):
            i = 2 * j + p + 2
            sig = f"PICK{i}" if i <= 6 else "CENTER"
            chans.extend([("LOW", sig, "SAFE"), (sig, "HIGH", "SAFE")])
        quad(300 + 13 * j, 24, chans)
    for j, (ref, val) in enumerate(
        [("LOW", "127k"), ("HIGH", "82.5k"), ("CENTER", "100k")]
    ):
        r(339 + 4 * j, 124, val + " 0.1%", P, ref)
        r(339 + 4 * j, 126.5, "10k 0.1%", ref, G)
    r(226, 124, "10k 0.1%", Z, "REV_REF")
    r(226, 126, "10k 0.1%", "REV_REF", B)
    c(230, 125, "10n", "REV_REF", B, rot=90)
    # Active-low set and reset with an additional diode into the common trip line
    gate_ic(
        240,
        125,
        "SN74HC132PWR",
        "1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC",
        [
            "SAFE",
            "QB",
            "HOLD",
            "RESET_N",
            "HOLD",
            "QB",
            B,
            "STOP",
            "WAIT",
            "WAIT",
            "ARM",
            "STOP",
            "STOP",
            A,
        ],
    )
    gate_ic(
        266,
        125,
        "SN74HC14PWR",
        "1A 1Y 2A 2Y 3A 3Y GND 4Y 4A 5Y 5A 6Y 6A VCC",
        [
            "DELAY",
            "OFF",
            "OFF",
            "PASS",
            "READY",
            "OUT_BLOCK",
            B,
            None,
            B,
            None,
            B,
            None,
            B,
            A,
        ],
    )
    r(230, 24, "10k", A, "SAFE")
    c(234, 24, "220p", "SAFE", B)
    r(239, 24, "10k", A, "READY")
    diode(245, 124, "TRIP", "HOLD")
    r(245, 126.5, "150k", "READY", "WAIT")
    c(249, 126, "1u 25V", "WAIT", B)
    diode(249, 123.5, "READY", "WAIT")
    fet(254, 125, "TRIP", B, "WAIT")
    fet(258, 125, "OUT_BLOCK", B, "WAIT")
    diode(244, 24, "RESET_N", "READY")
    r(272, 124, "33k", "ARM", "DELAY")
    c(272, 126.5, "1u 25V", "DELAY", B)
    diode(276, 124, "ARM", "DELAY")
    fet(280, 125, "TRIP", B, "DELAY")
    fet(284, 125, "OUT_BLOCK", B, "DELAY")
    for j, cmd in enumerate(("ARM", "PASS", "OFF")):
        x = 292 + 14 * j
        drive = "QUALIFIED" if cmd == "PASS" else cmd
        fet(x, 125, drive, B, f"K{cmd}")
        r(x + 4, 125, "100k", drive, B, rot=90)
        for n in range(2):
            r(x + 8, 123.5 + n * 3, "2.4k", "AUX_RAW", f"{cmd}{n}L0", "1206")
            r(250 + 15 * j + 6 * n, 24, "0", f"{cmd}{n}L5", f"K{cmd}")
    # Additional J6 switches share the channel gate and common source
    for number, i, x, y in [
        (601, 4, 283, 104.5),
        (603, 4, 283, 114.5),
        (605, 5, 293, 114.5),
    ]:
        for offset, drain in enumerate([lookup[i][0], f"LOAD{i}"]):
            put(
                f"Q{number + offset}",
                "AO3401A" if i == 4 else "AO3400A",
                "G S D",
                [f"PASS{i}", f"CS{i}", drain],
                SOT,
                x + offset * 5,
                y,
                180 if offset == 0 else 0,
                kind="MOS",
            )
    # The odd and even counts test separate groups of return leads
    put(
        "U601",
        "CD74HC4017PWR",
        "Q5 Q1 Q0 Q2 Q6 Q7 Q3 GND Q8 Q4 Q9 TC CE CP MR VCC",
        [
            "T4",
            "T2",
            "T7",
            "T8",
            "T10",
            "T5",
            "T3",
            B,
            "T11",
            "T9",
            "T6",
            "BEAT",
            B,
            "SCAN",
            B,
            A,
        ],
        SO + "TSSOP-16_4.4x5mm_P0.65mm",
        368,
        65,
        code="C2652998",
        kind="Counter",
    )
    put(
        "U602",
        "SN74HC14PWR",
        "1A 1Y 2A 2Y 3A 3Y GND 4Y 4A 5Y 5A 6Y 6A VCC",
        [
            "OSC",
            "SCAN",
            "T2",
            "EN2",
            "T3",
            "EN3",
            B,
            "EN4",
            "T4",
            "EN5",
            "T5",
            "EN6",
            "T6",
            A,
        ],
        QUAD,
        368,
        45,
        code="C6821",
        kind="SN74HC14PWR",
    )
    for y in [45, 65]:
        c(362.5, y, "100n", A, B, rot=90)
    r(357, 43.8, "100k", "SCAN", "OSC")
    c(357, 46, "4.7n", "OSC", B)
    for k in range(2, 7):
        y = 35.75 + 20 * (k - 2)
        ret = f"RET{k}"
        gate = f"RG{k}"
        put(
            f"Q{610 + k}",
            "AO3400A",
            "G S D",
            [gate, G, ret],
            SOT,
            365,
            y,
            180,
            kind="MOS",
        )
        put(f"Q{620 + k}", "2N7002", "G S D", [ret, B, "SAFE"], SOT, 370, y, kind="MOS")
        r(365, y - 3.3, "4.7k", f"EN{k}", gate)
        c(365, y + 3.3, "4.7n", gate, G)
        r(370, y - 3.3, "10k", A, ret)
        c(370, y + 3.3, "1n", ret, B)
    # The watchdog discharges only on carry edges so either stuck level blocks READY
    c(357, 64, "10n", "BEAT", "EDGE")
    r(357, 66, "1k", "EDGE", "PULSE")
    diode(357, 84, "PULSE", B)
    r(357, 86.5, "22k", "PULSE", B)
    put("Q631", "2N7002", "G S D", ["PULSE", B, "TIMEOUT"], SOT, 363, 85, kind="MOS")
    r(367, 84, "470k", A, "TIMEOUT")
    c(367, 86.5, "220n", "TIMEOUT", B)
    put("Q632", "2N7002", "G S D", ["TIMEOUT", B, "READY"], SOT, 371, 85, kind="MOS")
    # No jumper or shorting link joins the ten returns on the board
    put(
        "J7",
        "B5B-XH-A(LF)(SN)",
        "R1 R2 R3 R4 R5",
        [f"RET{k}" for k in range(7, 12)],
        JST.replace("B4B", "B5B").replace("1x04", "1x05"),
        389,
        80,
        90,
        "C157991",
        "ReturnPort",
    )
    put(
        "U603",
        "SN74HC14PWR",
        "1A 1Y 2A 2Y 3A 3Y GND 4Y 4A 5Y 5A 6Y 6A VCC",
        [
            "T7",
            "EN7",
            "T8",
            "EN8",
            "T9",
            "EN9",
            B,
            "EN10",
            "T10",
            "EN11",
            "T11",
            None,
            B,
            A,
        ],
        QUAD,
        382,
        42,
        code="C6821",
        kind="SN74HC14PWR",
    )
    # Both flip-flops clear when PASS drops. Only new carry edges can set QUALIFIED
    put(
        "U604",
        "SN74HC74PWR",
        "CLR1 D1 CLK1 PRE1 Q1 NQ1 GND NQ2 Q2 PRE2 CLK2 D2 CLR2 VCC",
        [
            "PASS",
            A,
            "BEAT",
            A,
            "FRESH",
            None,
            B,
            None,
            "QUALIFIED",
            A,
            "BEAT",
            "FRESH",
            "PASS",
            A,
        ],
        QUAD,
        382,
        110,
        code="C6761",
        kind="FreshEdges",
    )
    for y in [42, 110]:
        c(387.5, y, "100n", A, B, rot=90)
    for k in range(7, 12):
        y = 95 - 10 * (k - 7)
        ret = f"RET{k}"
        gate = f"RG{k}"
        put(f"Q{640 + k}", "AO3400A", "G S D", [gate, G, ret], SOT, 382, y, kind="MOS")
        put(
            f"Q{650 + k}",
            "2N7002",
            "G S D",
            [ret, B, "SAFE"],
            SOT,
            377,
            y,
            180,
            kind="MOS",
        )
        r(382, y - 3.3, "4.7k", f"EN{k}", gate)
        c(382, y + 3.3, "4.7n", gate, G)
        r(377, y - 3.3, "10k", A, ret)
        c(377, y + 3.3, "1n", ret, B)
    # Fixed shunts raise the set points from a safe untrimmed value
    r(74.15, 57.65, "158k 0.1% SEL", "U2_FB", G, ref="R710", rot=180)
    r(73.5, 97.85, "1.10k 0.1% SEL", "U13_FB", "-3V3_REG", ref="R711", rot=180)
    for ref, location in LOC.items():
        x, y, _angle = location
        if ref.startswith("R42") or ref == "R430":
            location[0] = 216.5
        if ref.startswith("C43") or ref == "C440":
            location[0] = 221.5
        if x in [247.8, 260.8, 273.8]:
            location[0] = x + 0.7
            location[1] = y + (0.95 if (y - 29.5) % 10 == 1 else -1)
            location[2] = 90
        if x in [235, 313] and ref.startswith("D"):
            location[0] += 0.55
        if y > 121:
            if ref in ["D536", "D537", "D539"]:
                location[2] = 90
            if x == 245:
                location[0] = 246
            if x == 249:
                location[0] = 250
            if ref == "Q552":
                location[0] = 257.6
        if ref == "C226":
            location[:] = [181.15, 104.65, 90]
        if ref == "D537":
            location[:] = [250, 126.45, 90]
        if ref == "C538":
            location[1] = 130.3
        if x == 235 and ref.startswith("D"):
            location[:] = [
                239.5 if (y - 30.5) % 20 == 0 else 244.8,
                y + (4 if (y - 30.5) % 20 == 0 else -6),
                0,
            ]
        if x == 235 and ref.startswith("R"):
            location[1] -= 0.6
        if ref == "D536":
            location[1] = 125.1
        if ref == "R661":
            location[1] = 129
        if ref == "Q551":
            location[0] = 253.5
        if ref in ["U560", "C536", "D539"]:
            location[1] = 127
    (HERE / "positions.json").write_text(json.dumps(LOC, indent=1))
