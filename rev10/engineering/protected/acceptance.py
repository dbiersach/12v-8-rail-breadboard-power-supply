#!/usr/bin/env -S uv run python
"""Stress the selected Rev 10 panel at the supplier's proposed acceptance limits."""

import csv
import re
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import routed
from socket_panel import DATA, PANEL

ROOT = PANEL.parent / "acceptance"
# Case, starting deck, regulated magnitude on each side of J6 and lead resistance
TESTS = {
    "screen_low": ("high_constant", 3.355, 20),
    "screen_high": ("high_ref", 3.380, 20),
    "screen_positive": ("one_sided", 3.355, 20),
    "screen_negative": ("negative_only", 3.355, 20),
    "added_path": ("open_idle", None, 20),
    "late_break": ("grid_return", None, 20),
    "aged": ("one_sided", None, 30),
    "cap_bias": ("one_sided", None, 20),
    "fixed_low": ("high_constant", None, 20),
    "fixed_high": ("grid500", None, 20),
    "frozen_one": ("clock_one", None, 20),
    "frozen_run": ("clock_running", None, 20),
    "return_copper": ("one_sided", None, 20),
    "return_stress": ("one_sided", 3.355, 30),
    "leak_light": ("light_cap", None, 20),
    "leak_heavy": ("heavy_cap", None, 20),
    "leak_fast": ("grid_leak", None, 20),
    "leak_fine": ("grid_leak", None, 20),
    "over_positive": ("late", None, 20),
    "j5_stress": ("high_constant", 3.355, 30),
    "continuous100": ("constant500", None, 20),
    "continuous250": ("constant500", None, 20),
    "wide_early": ("grid_leak", None, 20),
    "wide_late": ("late", None, 20),
    "limit_start": ("grid_leak", None, 20),
    "limit_fast": ("grid_leak", None, 20),
    "limit_negative": ("late", None, 20),
    "limit_positive": ("late", None, 20),
}


def prepare(name: str) -> Path:
    """Apply each stress at the physical node that experiences it."""
    case, target, lead = TESTS[name]
    folder = ROOT / name
    folder.mkdir(exist_ok=True, parents=True)
    src = PANEL / case
    path = folder / (name + ".cir")
    deck = (src / (case + ".cir")).read_text()
    supply = (src / "supply.inc").read_text()
    if name.startswith("fixed_"):
        # Keep the nominal fitted divider and vary only the internal reference
        factor = (0.591 if name == "fixed_low" else 0.609) / 0.600
        for i in (1, 2, 13):
            supply, count = re.subn(
                rf"(?m)^(Bref{i} .*min\()([0-9.]+)",
                lambda m: m[1] + f"{float(m[2]) * factor:.10f}",
                supply,
            )
            assert count == 1
        if name == "fixed_high":
            deck, count = re.subn(
                r"(?m)^(Bdump[45] .+?-)[0-9.]+\)/",
                lambda m: m[1] + f"{1.225 * (1 + 35.7 / 20) * 0.995:.10f})/",
                deck,
            )
            assert count == 2
    if name in ("leak_light", "leak_heavy"):
        assert deck.count("I=350u*limit") == 10
        deck = deck.replace("I=350u*limit", "I=750u*limit")
    if name.startswith(("wide_", "limit_")):
        early = case == "grid_leak"
        sign = 1 if early else -1
        if name.startswith("wide_"):
            # Comparator temperature extremes plus 30 K of monitor offset and gain drift
            offset = sign * 5.5
            deck, count = re.subn(
                r"(?m)^\.param ampgain=.*$",
                f".param ampgain={100 + sign * 0.021} ampoffset={sign * 13}u cmpbias={offset}m",
                deck,
            )
        else:
            # Map measured whole-channel acceptance endpoints to equivalent offsets
            direction = (-1, -1, 1, -1, 1, 1, 1, 1, -1, 1, 1, 1, 1)
            static = routed.crossing(
                1, tuple(sign * k for k in direction), routed.LADDER
            )
            limit_ma = 27.5 if early else 29.5
            offset = sign * 2.5 + (static - limit_ma) * 0.05 * (
                1 + sign * 0.01
            ) * 100 * (1 + sign * 0.00015)
            deck, count = re.subn(r"cmpbias=[-0-9.]+m", f"cmpbias={offset:.9f}m", deck)
        assert count == 1
    if name in ("leak_fast", "limit_fast"):
        assert "Crise rise 0 3u" in deck
        deck = deck.replace("Crise rise 0 3u", "Crise rise 0 2.4u")
    if name == "leak_fine":
        deck = deck.replace("454m 180m 1u uic", "454m 180m 0.5u uic")
        assert "454m 180m 0.5u" in deck
    if name in ("over_positive", "limit_positive"):
        deck, count = re.subn(
            r"(?m)^Bfault .*",
            "Bfault jack_p5 ret5 I=V(fault)*V(jack_p5,ret5)/1000",
            deck,
        )
        assert count == 1
    if name.startswith("continuous"):
        current = name.removeprefix("continuous")
        for polarity in ("p", "n"):
            deck, count = re.subn(
                rf"(?m)^V{polarity} cmd_{polarity} .*",
                f"V{polarity} cmd_{polarity} 0 PWL(0 0 441m 0 441.001m {current}m)",
                deck,
            )
            assert count == 1
    if name.startswith("frozen_"):
        # A counter stopped at Q0 holds carry high and RET7 isolated
        stop = 400 if name == "frozen_one" else 410
        deck = deck.replace("Vcarry beat gin", "Vcarry carry_raw gin")
        deck = deck.replace("Vscan7 enable7 gin", "Vscan7 scan_raw gin")
        deck = deck.replace(
            ".end\n",
            f"Vfreeze freeze gin PWL(0 0 {stop}m 0 {stop}.00005m 5)\n"
            "Bcarry beat gin V=max(V(carry_raw,gin),V(freeze,gin))\n"
            "Ben7 enable7 gin V=min(V(scan_raw,gin),5-V(freeze,gin))\n.end\n",
        )
    if target is not None:
        j5 = 5.115 if name == "screen_high" else 5.025
        supply, count = re.subn(
            r"(?m)^(Bref1 .*min\()[0-9.]+", lambda m: m[1] + str(j5), supply
        )
        assert count == 1
        for i in (2, 13):
            supply, count = re.subn(
                rf"(?m)^(Bref{i} .*min\()[0-9.]+", lambda m: m[1] + str(target), supply
            )
            assert count == 1
    deck = re.sub(r"(?m)^(L(?:panel|wire)\w+ .*?) Rser=20m$", rf"\1 Rser={lead}m", deck)
    if name in ("return_copper", "return_stress"):
        temp = routed.TEMPERATURE[routed.CASES[case][1]]
        with (DATA / "return_routes.csv").open() as stream:
            for row in csv.DictReader(stream):
                j = row["net"].removeprefix("RET")
                copper = float(row["series_mohm_20C"]) * (1 + 0.00393 * (temp - 20))
                deck, count = re.subn(
                    rf"(?m)^(Lwire{j} .* Rser=)\d+m$",
                    lambda m, copper=copper: m[1] + f"{lead + copper:.5f}m",
                    deck,
                )
                assert count == 1
        if name == "return_copper":
            deck = deck.replace(
                "Vbreak intact 0 PWL(0 5 444m 5 444.001m 0)", "Vbreak intact 0 5"
            )
            assert "Vbreak intact 0 5" in deck
    if name == "added_path":
        deck = deck.replace(".end\n", "Rexternal bar 0 1m\n.end\n")
    if name == "late_break":
        deck = deck.replace("444m 5 444.001m 0", "445.001m 5 445.002m 0")
        assert "Vbreak intact 0 PWL(0 5 445.001m" in deck
    if name in ("cap_bias", "return_stress"):
        deck = re.sub(
            r"(?m)^(Csocket\w+ \S+ \S+ )(\S+)",
            lambda m: m[1] + ("500n" if m[2] == "1u" else "110n"),
            deck,
        )
    path.write_text(deck)
    (folder / "supply.inc").write_text(supply)
    (folder / (name + ".plt")).write_bytes((src / (case + ".plt")).read_bytes())
    return path


def main() -> None:
    """Measure demand, dropout, scan and fault timing in the guarded assembly."""
    if sys.argv[1] != "tables":
        with ThreadPoolExecutor(6) as pool:
            list(pool.map(routed.fixture.source.run, [prepare(name) for name in TESTS]))
    routed.fixture.RUNS = ROOT
    rows = []
    with zipfile.ZipFile(DATA / "acceptance.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for name, (template, _, _) in TESTS.items():
            routed.CASES[name] = routed.CASES[template]
            rows.extend(routed.measure(name))
            for item in (name + ".cir", name + ".plt", "supply.inc"):
                path = ROOT / name / item
                archive.write(path, str(path.relative_to(ROOT)))
    path = DATA / "acceptance.csv"
    with path.open("w", newline="") as stream:
        out = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
