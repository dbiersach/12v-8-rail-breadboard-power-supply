#!/usr/bin/env -S uv run python
"""Run Rev 10 output-path sensitivity cases using the routed copper and thermal table."""

import csv
import re
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "verification"
STUDY = HERE.parents[1] / "simulation/ltspice/rail_steps"
sys.path.insert(0, str(STUDY / "protected_outputs"))
sys.path.insert(0, str(STUDY / "protection"))
import protected_outputs as fixture
from check_outputs import crossing
from measure_faults import read_traces

import trim

fixture.RUNS = HERE / "work/routed"
CASES = {
    "grid25": ("design25", "sixteen60"),
    "grid500": ("design500", "sixteen60"),
    "bare500": ("design500", "bare"),
    "grid_return": ("design_open", "sixteen60"),
    "grid_stall": ("design_stall", "sixteen60"),
    "grid100": ("design500", "sixteen60"),
}
for variant in (
    "constant500",
    "high_loss",
    "motor",
    "motor_slow",
    "grid50",
    "light_cap",
    "heavy_cap",
    "grid_leak",
    "late",
    "broken",
    "return_fine",
    "open_idle",
    "open_balanced",
    "pilot_open",
    "one_sided",
    "negative_only",
    "clock_stop",
    "blind_bar",
    "high_constant",
    "low_ref",
    "high_ref",
    "weak_corner",
    "clock_one",
    "clock_running",
    "clock_high",
    "clock_never",
    "open7",
    "open8",
    "open9",
    "open10",
    "open11",
    "open2",
    "open3",
    "open4",
    "open5",
    "before_start",
    "no_break",
):
    CASES[variant] = ("design500", "sixteen60")
# Round up the full-load thermal envelope for hot conductor and switch losses
TEMPERATURE = {"sixteen60": 54.0, "bare": 60.0}
LADDER = (536, 487, 1000, 8200, 330)
with (DATA / "routes.csv").open() as f:
    ROUTES = {int(r["channel"]): float(r["series_mohm_20C"]) for r in csv.DictReader(f)}


def return_network(deck: str, name: str) -> str:
    """Connect a common remote bus and test one board-end contact per count."""
    if name in ("one_sided", "open_idle"):
        deck = re.sub(r"^Vn cmd_n .*", "Vn cmd_n 0 0", deck, flags=re.MULTILINE)
    if name in ("open_idle", "negative_only"):
        deck = re.sub(r"^Vp cmd_p .*", "Vp cmd_p 0 0", deck, flags=re.MULTILINE)
    if name in ("grid_return", "return_fine", "blind_bar"):
        deck = re.sub(
            r"^(Cgap|Slink|Vlink|\.model wire) .*", "", deck, flags=re.MULTILINE
        )
    fault = name in (
        "grid_return",
        "return_fine",
        "blind_bar",
        "open_idle",
        "open_balanced",
        "one_sided",
        "negative_only",
    )
    individual = re.fullmatch(r"open(\d+)", name)
    branch = int(individual[1]) if individual else 6
    fault = fault or bool(individual) or name == "before_start"
    network = [
        ".model link_sw SW(Ron=1m Roff=1G Vt=2.5 Vh=-2.4)",
        "Vbreak intact 0 PWL(0 5 444m 5 444.001m 0)",
        ".model ret_body D(Ron=60m Vfwd=.5 Roff=1G)",
    ]
    stop = {
        "clock_stop": 74,
        "clock_one": 80,
        "clock_running": 82,
        "clock_high": 79,
        "clock_never": 0,
    }.get(name)
    # The two banks share each socket lug but have independent conductors
    for j, pair in enumerate(("15", "12", "9", "5", "3v3") * 2, 2):
        deck = re.sub(f"^Lret{pair} .*", "", deck, flags=re.MULTILINE)
        turn = 0.5 + (j - 2) if j < 7 else j - 7
        cable = 10 if j in (6, 11) else 35
        if j < 7:
            network.append(f"Rbar{j} ret{pair} bar 2m")
        network.extend(
            [
                f"Lwire{j} ret{pair} end{j} 50n Rser={cable}m",
                f"Swire{j} end{j} contact{j} {'intact' if fault and j == branch else 'five'} 0 link_sw",
                f"Cgap{j} end{j} contact{j} 100p",
                f"Rtest{j} aux5 contact{j} 10k",
                f"Ctest{j} contact{j} gin 1n",
                f"Rgate{j} enable{j} rg{j} 4.7k",
                f"Cgate{j} rg{j} 0 5.5n",
                f"Dbody{j} 0 contact{j} ret_body",
                f"Breturn{j} contact{j} 0 I=V(contact{j})*(1n+limit((V(rg{j})-1.3)/2.7,0,1)/.040)",
                f".save V(contact{j}) I(Lwire{j})",
            ]
        )
        if name == "blind_bar" or stop == 0:
            network.append(f"Vscan{j} enable{j} gin 5")
        else:
            pulse = f"PULSE(5 0 {turn}m 50n 50n 499.9u 5m)"
            if stop is not None:
                pulse = pulse[:-1] + f" {stop})"
            network.append(f"Vscan{j} enable{j} gin {pulse}")
    if name == "before_start":
        network[1] = "Vbreak intact 0 0"
    if name == "pilot_open":
        deck = deck.replace(
            "Rsense3v3 ret3v3 pick3v3 10k", "Rsense3v3 pilotwire pick3v3 10k"
        )
        network.append("Sbroken pilotwire ret3v3 intact 0 link_sw")
    # AC coupling prevents a static high carry from satisfying the watchdog
    cycles = f" {stop})" if stop else ")"
    carry = f"PULSE(0 5 5m 50n 50n 2.5m 5m{cycles}"
    if name == "clock_never":
        carry = "0"
    if name == "clock_high":
        carry = "PWL(0 0 1m 5)"
    network.extend(
        [
            f"Vcarry beat gin {carry}",
            "Cedge beat edge 10n",
            "Redge edge pulse 1k",
            "Rpulse pulse gin 22k",
            "Dedge gin pulse ret_body",
            "Srefresh timeout gin pulse gin refresh",
            ".model refresh SW(Ron=5 Roff=1G Vt=2 Vh=-.1)",
            "Rtimeout aux5 timeout 470k",
            "Ctimeout timeout gin 220n",
            ".save V(timeout) V(rg6)",
        ]
    )
    deck = deck.replace(
        "Bready ready 0 V=if(", "Bready ready 0 V=if((V(timeout,gin)<1.5)&("
    ).replace("),5,0)\nRvalid", ")),5,0)\nRvalid")
    # Master and slave sample on opposite phases. Both stages clear when PASS falls
    deck = re.sub(
        r"(?m)^Bpermit .*",
        "Brequest request 0 V=if((V(timeout,gin)<1.5)&(V(connect)>3)&(V(trip)<2.5),5,0)",
        deck,
    )
    network.extend(
        [
            "Bsample sample 0 V=if(V(beat,gin)<2,5,0)",
            "Bstore store 0 V=if(V(beat,gin)>3,5,0)",
            "Bclear clear 0 V=if(V(request)<2.5,5,0)",
            ".model sampler SW(Ron=100 Roff=1T Vt=2.5 Vh=.05)",
            ".model discharge SW(Ron=1 Roff=1T Vt=2.5 Vh=.05)",
            ".save V(request) V(fresh) V(permit) V(beat)",
        ]
    )
    for suffix, data, out in [("1", "request", "fresh"), ("2", "fresh", "permit")]:
        network.extend(
            [
                f"Sm{suffix} {data} dmaster{suffix} sample 0 sampler",
                f"Cm{suffix} dmaster{suffix} 0 100p",
                f"Bbuf{suffix} buf{suffix} 0 V=if(V(dmaster{suffix})>2.5,5,0)",
                f"Ss{suffix} buf{suffix} dslave{suffix} store 0 sampler",
                f"Cs{suffix} dslave{suffix} 0 100p",
                f"Sclrm{suffix} dmaster{suffix} 0 clear 0 discharge",
                f"Sclrs{suffix} dslave{suffix} 0 clear 0 discharge",
                f"Boutput{suffix} {out} 0 V=if(V(dslave{suffix})>2.5,5,0)",
            ]
        )
    return deck.replace(".end\n", "\n".join(network) + "\n.end\n")


def prepare(name: str) -> Path:
    """Derate conductors and FETs at the calculated upper board temperature."""
    template, array = CASES[name]
    temp = TEMPERATURE[array]
    fixture.TESTS[name] = (
        fixture.Test(ma=100, buffered=True, esr=10)
        if name == "grid100"
        else fixture.TESTS[template]
    )
    custom = {
        "return_fine": fixture.Test(
            esr=10, buffered=True, event="return_open", step=0.25
        ),
        "blind_bar": fixture.TESTS["design_open"],
        "open_idle": fixture.Test(esr=10, buffered=True),
        "open_balanced": fixture.Test(ma=500, esr=10, buffered=True),
        "pilot_open": fixture.Test(esr=10, buffered=True),
        "clock_stop": fixture.Test(esr=10, buffered=True),
        "grid50": fixture.Test(ma=50, esr=10, buffered=True),
        "light_cap": fixture.Test(esr=10, bias=1, cap=8, buffered=True, event="loaded"),
        "heavy_cap": fixture.Test(
            esr=10, bias=1, cap=12, buffered=True, event="loaded"
        ),
        "late": fixture.Test(esr=10, bias=-1, buffered=True, event="over_neg"),
        "broken": fixture.Test(esr=10, buffered=True, event="failed"),
        "grid_leak": fixture.TESTS["design25"],
        "motor": fixture.TESTS["design_motor"],
        "motor_slow": fixture.TESTS["design_motor"],
    }
    if name in custom:
        fixture.TESTS[name] = custom[name]
    path = fixture.prepare(name)
    plot = path.with_suffix(".plt")
    plot.write_text(plot.read_text().replace(",0,0,0.02,0.18)", ",0.18,0,0.02,0.454)"))

    def shift(s: str) -> str:
        s = re.sub(
            r"(?<![\d.])(33[14578]|34[045])(?=m|\.\d+m)",
            lambda m: str(int(m[0]) + 110),
            s,
        )
        return re.sub(
            r"(?m)^\+ (33\d{7})n", lambda m: "+ " + str(int(m[1]) + 110000000) + "n", s
        )

    inc = path.with_name("supply.inc")
    supply = shift(inc.read_text())
    corner = {"high_ref": 1, "low_ref": -1, "weak_corner": -1}.get(name, 0)
    reference = 0.6 + 0.009 * corner
    _, j5, resistance = trim.j5_setting(
        reference, 0.001 * corner, -0.001 * corner, -0.0001 * corner
    )
    pos = trim.setting(
        "R710",
        reference,
        0.001 * corner,
        -0.001 * corner,
        0.001 * corner,
        0.001 * corner,
    )
    neg = trim.setting(
        "R711",
        reference,
        0.001 * corner,
        -0.001 * corner,
        0.001 * corner,
        0.001 * corner,
    )
    for old, new in (
        ("4.9920000*V(ramp1)", f"{j5:.10f}*V(ramp1)"),
        ("Rfb1 rawp5 0 83.2k", f"Rfb1 rawp5 0 {resistance}"),
        (
            "3.329411765*V(ramp2)",
            f"{pos[2]:.10f}*V(ramp2)",
        ),
        (
            "3.338461538*V(ramp13)",
            f"{neg[2]:.10f}*V(ramp13)",
        ),
        ("Rfb2 rawp3v3 0 28.3k", f"Rfb2 rawp3v3 0 {pos[3]}"),
        ("Rfb13 0 rawn3v3 217", f"Rfb13 0 rawn3v3 {neg[3]}"),
    ):
        assert supply.count(old) == 1
        supply = supply.replace(old, new)
    inc.write_text(supply + "\nRscanner aux5 gin 2.5k\n")
    deck = shift(path.read_text()).replace(".temp 27", f".temp {temp}")
    deck = deck.replace("Crise rise 0 1u", "Crise rise 0 3u")
    for ref, nominal in enumerate(LADDER[:2], 230):
        deck = re.sub(
            rf"(?m)^(R{ref} \S+ \S+ )([0-9.]+)$",
            lambda m, nominal=nominal: m[1] + str(float(m[2]) * nominal / 510),
            deck,
        )
    ready = []
    extra = []
    for i, rail in enumerate(fixture.source.rails.RAILS, 1):
        v = float(rail[1:].replace("v", "."))
        positive = rail[0] == "p"
        idx = [15, 12, 9, 5, 3.3].index(v)
        wire = ROUTES[i] * (1 + 0.00393 * (temp - 20))
        mos = (55 if positive else 32) * (1 + 0.006 * (temp - 25))
        mos = mos / {4: 3, 5: 2}.get(i, 1)
        if name in ("high_loss", "high_constant", "weak_corner"):
            wire *= 1.15
            mos *= 1.5
        load = f"jack_{rail}"
        hi, lo = (load, "0") if positive else ("0", load)
        line = f"dut_{rail}"
        cap = f"cap_{rail}"
        ret = f"ret{rail[1:]}"
        deck = re.sub(
            f"^L{rail} (.*) 50n$",
            rf"L{rail} \1 50n Rser={wire * 0.6:.4f}m",
            deck,
            flags=re.MULTILINE,
        )
        deck = re.sub(
            f"^Bport{rail} .*$",
            lambda m, wire=wire, mos=mos, ret=ret: (
                m[0]
                .replace("/.01,", f"/{(wire * 0.4 + 2 * mos) * 0.001:.7f},")
                .replace("," + ret + ")", ",0)")
            ),
            deck,
            flags=re.MULTILINE,
        )
        for start in [f"C{rail} ", f"Cport{rail} ", f"Dfly{rail} ", f"Bdump{i} "]:
            deck = re.sub(
                "^" + start + ".*$",
                lambda m, ret=ret: m[0].replace(ret, "0").replace(" 220n ", " 1.1u "),
                deck,
                flags=re.MULTILINE,
            )
        if name in (
            "constant500",
            "one_sided",
            "negative_only",
            "high_constant",
            "weak_corner",
            "low_ref",
        ):
            deck = re.sub(
                rf"^B{rail}load .*",
                f"B{rail}load {hi if positive else ret} {ret if positive else lo} I=V(cmd_{'p' if positive else 'n'})*limit(V({hi},{lo}),0,1)",
                deck,
                flags=re.MULTILINE,
            )
        if i == 3:
            threshold = 1.225 * (1 + 64.2 / 20) * (0.995 if name == "high_ref" else 1)
            deck = re.sub(
                r"^Bdump3 .*",
                f"Bdump3 {hi} {lo} I=limit((V({hi},{lo})-{threshold:.10f})/.09,0,1)",
                deck,
                flags=re.MULTILINE,
            )
        if i in (4, 5):
            threshold = 1.225 * (1 + 35.7 / 20) * (0.995 if name == "high_ref" else 1)
            deck = re.sub(
                f"^Bdump{i} .*",
                f"Bdump{i} {hi} {lo} I=limit((V({hi},{lo})-{threshold})/.09,0,.50)",
                deck,
                flags=re.MULTILINE,
            )
        if name in ("motor", "motor_slow") and i == 4:
            # J6.3 local dump, comparator and gate approximated by one pole
            threshold = 1.225 * (1 + 35.7 / 20) * 1.005
            extra.extend(
                [
                    f"Bcmd dcmd 0 V=limit(500*(V({hi})-{threshold}),0,1)",
                    "Rresp dcmd dgate 1k",
                    "Cresp dgate 0 " + ("5n" if name == "motor_slow" else "330p"),
                ]
            )
            deck = re.sub(
                "^Bdump4 .*",
                f"Bdump4 {hi} 0 I=V(dgate)*V({hi})/6.85",
                deck,
                flags=re.MULTILINE,
            )
        rp = [274, 215, 158, 84.5, 51.1][idx]
        rn = [523, 422, 316, 187, 127][idx]
        if positive:
            ready.append(f"(V({cap},gin)>{0.5 * (1 + rp / 10):.6f})")
            extra.append(f"Rcheck{i} {cap} gin {(rp + 10) * 10}k")
        else:
            ready.append(f"(V(gin,{cap})>{2.8 * rn / 100 - 0.5:.6f})")
            extra.append(f"Rcheck{i} prec {cap} {(rn + 100) * 10}k")
        extra.append(f"Blocal{i} {hi} {lo} I=350u*limit(V({hi},{lo}),0,1)")
        extra.append(
            f"Bdrive{i} {line if positive else '0'} {'0' if positive else line} I={max(30, (2 * v - 5) * 2 / 0.15):.3f}u*limit(V(armed)/5,0,1)"
        )
    deck = re.sub(
        "^Bready .*",
        "Bready ready 0 V=if(" + "&".join(ready) + ",5,0)",
        deck,
        flags=re.MULTILINE,
    )
    deck = deck.replace("Rvalid ready valid 1k", "Rvalid ready valid 160k").replace(
        "Cvalid valid 0 100n", "Cvalid valid 0 1u"
    )
    deck = deck.replace(
        "Rconnect armed connect 1k", "Rconnect armed connect 33k"
    ).replace("Cconnect connect 0 100n", "Cconnect connect 0 1u")
    deck = deck.replace("Ron=5m Roff", "Ron=65m Roff").replace(
        "Crun run 0 1n", "Crun run 0 20n"
    )
    deck = re.sub(r"(?m)^Rpull(\w+) aux5", r"Rpull\1 prec", deck)
    deck = re.sub(r"(?m)^(Rsense\w+ .*?) 1$", r"\1 10k", deck)
    deck = return_network(deck, name)
    tests = [
        f"((V(pick{p})<.24088)|(V(pick{p})>.35676))"
        for p in ["15", "12", "9", "5", "3v3"]
    ]
    tests.extend(f"(V(contact{k},gin)>2.5)" for k in range(2, 12))
    deck = re.sub(
        r"^Bpilot .*",
        "Bpilot pilot 0 V=if((V(prec,gin)>3.2)&(" + "|".join(tests) + "),5,0)",
        deck,
        flags=re.MULTILINE,
    )
    deck = deck.replace(".end\n", "\n".join(extra) + "\n.end\n")
    assert deck.count("50n Rser=") >= 10 and deck.count("1.1u Rser=50m") == 10

    if name.startswith("motor"):
        assert "445m 4.2 447m 0" in deck
    if name == "no_break":
        deck = re.sub("^Vn cmd_n .*", "Vn cmd_n 0 0", deck, flags=re.MULTILINE)
    if name == "grid_leak":
        deck = deck.replace("I=350u*limit", "I=750u*limit")
    if name == "broken":
        assert "Rcharge0 dut_p15 cap_p15 1G" in deck
    path.write_text(deck, encoding="ascii")
    return path


def measure(name: str) -> list[dict]:
    """Measure signed startup, demand, first fault and release at the remote return."""
    stem = fixture.RUNS / name / name
    log = stem.with_suffix(".log").read_text()
    assert "Total elapsed time" in log and not re.search(
        "failed|warning|error:|tolerance relaxed", log, re.IGNORECASE
    ), name
    a = read_traces(stem.with_suffix(".raw"))
    t = a["time"] * 1000 + 180
    assert (
        stem.with_suffix(".log").stat().st_mtime
        >= stem.with_suffix(".cir").stat().st_mtime
    ), name
    assert abs(t[-1] - 454) < 0.001

    def first(node: str) -> float | str:
        hits = np.flatnonzero(a[f"V({node})"] > 2.5)
        return round(float(t[hits[0]]), 6) if hits.size else ""

    run = np.flatnonzero(a["V(run)"] > 2.5)
    timing = {
        "armed_ms": first("armed"),
        "run_ms": first("run"),
        "request_ms": first("request"),
        "first_edge_ms": first("fresh"),
        "qualified_ms": first("permit"),
        "last_run_ms": round(float(t[run[-1]]), 6) if run.size else "",
        "trip_ms": first("trip"),
    }

    def span(start: float, end: float) -> slice:
        """Use half-open intervals so adjacent windows never double-count a sample."""
        return slice(t.searchsorted(start), t.searchsorted(end))

    step = span(441, 444)
    startup = span(400, 441)
    line = span(450, 454)
    event = span(444, 448)
    settled = span(442, 444)
    scan = span(444, 450)
    demand = span(443.5, 444)
    rows = []
    for i, rail in enumerate(fixture.source.rails.RAILS, 1):
        target = float(rail[1:].replace("v", ".")) * (1 if rail[0] == "p" else -1)
        v = a[f"V(jack_{rail})"] - a[f"V(ret{rail[1:]})"]
        current = a[f"I(R{199 + i})"]
        motor = a.get("I(Lmotor)")
        j = [15, 12, 9, 5, 3.3].index(abs(target)) + 2
        rows.append(
            {
                "deck": name,
                "rail": rail,
                "temp_C": TEMPERATURE[CASES[name][1]],
                **timing,
                "startup_peak_shunt_mA": round(
                    float(np.abs(current[startup]).max()) * 1000, 4
                ),
                "startup_min_comparator_margin_mV": round(
                    float(a[f"V(m{i})"][startup].min()) * 1000, 5
                ),
                "demand_V": round(float(np.mean(v[demand])), 5),
                "step_min_V": round(float(v[step].min()), 6),
                "step_max_V": round(float(v[step].max()), 6),
                "line_min_V": round(float(v[line].min()), 6),
                "line_max_V": round(float(v[line].max()), 6),
                "error_pct": round(float(max(abs(v[step] / target - 1)) * 100), 4),
                "peak_shunt_mA": round(float(max(abs(current[step])) * 1000), 3),
                "peak_motor_mA": round(float(max(abs(motor[event])) * 1000), 3)
                if i == 4 and motor is not None
                else "",
                "board_contact_peak_V": round(
                    float(a[f"V(contact{j})"][scan].max()), 5
                ),
                "j7_contact_peak_V": round(
                    float(a[f"V(contact{j + 5})"][scan].max()), 5
                ),
                "settled_pp_mV": round(float(np.ptp(v[settled])) * 1000, 4),
                "dump_peak_mA": round(
                    float(a[f"I(Bdump{i})"][span(400, 444)].max()) * 1000, 3
                ),
                "return_peak_mV": round(
                    float(max(abs(a[f"V(ret{rail[1:]})"][event])) * 1000), 4
                ),
                "event_min_V": round(float(min(v[event])), 5),
                "event_max_V": round(float(max(v[event])), 5),
            }
        )
    return rows


def bounds() -> None:
    """Compare the four switch positions over 8,192 sets of endpoint errors."""
    ladder = LADDER
    with (DATA / "thresholds.csv").open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["setting_mA", "min_mA", "nominal_mA", "max_mA"])
        for tap, ma in enumerate((25, 50, 100, 500), 1):
            values = [crossing(tap, s, ladder) for s in product((-1, 1), repeat=13)]
            out.writerow(
                [
                    ma,
                    round(min(values), 4),
                    round(crossing(tap, (0,) * 13, ladder), 4),
                    round(max(values), 4),
                ]
            )
    with (DATA / "thresholds_wide.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["setting_mA", "min_mA", "max_mA"])
        for tap, ma in enumerate((25, 50, 100, 500), 1):
            wide = []
            for signs in product((-1, 1), repeat=13):
                # Recover the tap voltage difference before including drift
                shunt = 0.05 * (1 + 0.01 * signs[12])
                gain = 100 * (1 + 0.00015 * signs[10])
                base = crossing(tap, signs, LADDER) * 0.001
                delta = (base * shunt + signs[11] * 10e-6) * gain + signs[9] * 0.0025
                stressed_gain = 100 * (1 + 0.00021 * signs[10])
                current = (
                    (delta - signs[9] * 0.0055) / stressed_gain - signs[11] * 13e-6
                ) / shunt
                wide.append(1000 * current)
            writer.writerow([ma, round(min(wide), 4), round(max(wide), 4)])


def bundle() -> None:
    """Keep each exact deck with its relative supply include and plot settings."""
    with zipfile.ZipFile(DATA / "cases.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for name in CASES:
            for file in (name + ".cir", name + ".plt", "supply.inc"):
                path = fixture.RUNS / name / file
                assert b":\\" not in path.read_bytes()
                archive.write(path, str(path.relative_to(fixture.RUNS)))


if __name__ == "__main__":
    if sys.argv[1] != "tables":
        jobs = [prepare(n) for n in (sys.argv[2:] or CASES)]
        with ThreadPoolExecutor(8) as pool:
            list(pool.map(fixture.source.run, jobs))
    rows = [r for n in CASES for r in measure(n)]
    output = DATA / "routed.csv"
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    bounds()
    bundle()
    print(f"Saved {output}")
