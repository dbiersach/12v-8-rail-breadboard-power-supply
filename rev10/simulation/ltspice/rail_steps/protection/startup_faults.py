#!/usr/bin/env -S uv run python
"""Generate Rev 10 averaged decks with shunt feedback and a shared shutdown."""

import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
sys.path.insert(0, str(HERE.parent))
import rail_steps as rails


@dataclass(frozen=True)
class Trial:
    """Use positive stress for an early trip and negative stress for a late trip."""

    setting: int = 25
    uf: float = 10
    nh: int = 50
    esr: int = 20
    bias: int = 0
    step: float = 1
    event: str = "normal"
    board: float = 1
    ramp: int = 100
    fuse: int = 78
    weak: bool = False
    series: int = 0
    delay: float = 8
    demand: int = 25
    spread: float = 0.1
    pair: str = ""
    soft_us: int = 0
    knee: float = 0.38
    pulse_us: int = 0
    gate_command: bool = False


CASES = {
    "start25": Trial(),
    "start50": Trial(setting=50),
    "start100": Trial(setting=100),
    "start500": Trial(setting=500, demand=500),
    "start25_fine": Trial(step=0.25),
    "start50_fine": Trial(setting=50, step=0.25),
    "small": Trial(uf=2.2),
    "middle": Trial(uf=4.7),
    "low_cap": Trial(uf=8, esr=40, nh=40, ramp=110),
    "high_cap": Trial(uf=12, esr=10, nh=60, ramp=90),
    "early": Trial(bias=1),
    "late": Trial(bias=-1),
    "weak": Trial(setting=500, weak=True, fuse=153, board=0.5, demand=500),
    "over_pos": Trial(setting=500, event="over_pos"),
    "over_neg": Trial(setting=500, event="over_neg"),
    "discharge": Trial(setting=500, event="discharge"),
    "return_open": Trial(setting=500, event="return_open"),
    "charge25": Trial(series=680),
    "charge_early": Trial(series=680, bias=1),
    "charge_late": Trial(series=680, bias=-1),
    "charge_high": Trial(
        series=680, uf=12, esr=10, nh=60, board=0.5, ramp=110, fuse=153
    ),
    "charge_low": Trial(series=680, uf=8, esr=40, nh=40, ramp=90),
    "charge20_early": Trial(series=680, demand=20, bias=1),
    "charge_pos": Trial(series=680, event="over_pos"),
    "charge_neg": Trial(series=680, event="over_neg"),
    "charge_late_fault": Trial(series=680, event="over_neg", bias=-1, delay=16),
    "charge_500": Trial(series=680, setting=500, demand=500),
    "small_early": Trial(uf=2.2, bias=1),
    "discharge_slow": Trial(setting=500, event="discharge", delay=16),
    "over_pos_fast": Trial(setting=500, event="over_pos", delay=4),
    "over_neg_late": Trial(setting=500, event="over_neg", delay=16, bias=-1),
    "early_limit": Trial(series=680, bias=1, spread=0.15),
    "late_limit": Trial(series=680, bias=-1, spread=0.15, event="over_neg"),
    "limit20": Trial(series=680, bias=1, spread=0.15, demand=20),
    "limit40": Trial(series=680, bias=-1, spread=0.15, event="fault40"),
    "limit500": Trial(setting=500, bias=1, spread=0.15, demand=500),
    "limit100": Trial(setting=100, bias=1, spread=0.15, demand=100, uf=12, board=0.5),
    "only_j2": Trial(pair="15"),
    "only_j3": Trial(pair="12"),
    "only_j4": Trial(pair="9"),
    "only_j5": Trial(pair="5"),
    "only_j6": Trial(pair="3v3"),
    "open25": Trial(series=680, event="return_open"),
    "open25_fine": Trial(series=680, event="return_open", step=0.5),
    "soft25": Trial(soft_us=500),
    "soft50": Trial(setting=50, soft_us=500, demand=50),
    "soft100": Trial(setting=100, soft_us=500, demand=100),
    "soft25_short": Trial(soft_us=100),
    "clamp25": Trial(knee=0.15),
    "clamp50": Trial(setting=50, knee=0.15, demand=50),
    "pulse3": Trial(series=680, event="over_neg", pulse_us=3),
    "pulse10": Trial(series=680, event="over_neg", pulse_us=10),
    "pulse10_late": Trial(
        series=680, event="over_neg", pulse_us=10, bias=-1, spread=0.15
    ),
    "precharge_loaded": Trial(series=680, event="loaded"),
    "charge_fast": Trial(series=680, step=0.5),
    "gated25": Trial(gate_command=True),
    "gated50": Trial(setting=50, demand=50, gate_command=True),
    "gated100": Trial(setting=100, demand=100, gate_command=True),
    "gated_charge": Trial(series=680, gate_command=True),
    "gated_limit": Trial(series=680, gate_command=True, bias=1, spread=0.15),
    "gated_open": Trial(series=680, gate_command=True, event="return_open"),
}


def protection(case: Trial) -> list[str]:
    """Connect the trip ladder and ten signed shunt measurements to the power stages."""
    b = case.bias
    sel = {25: 1, 50: 2, 100: 3, 500: 4}[case.setting]
    ladder = (HERE.parents[1] / "trip.cir").read_text().splitlines()
    lines = [
        f".param sel={sel}",
        ".model onoff SW(Ron=10 Roff=1T Vt=2.5 Vh=.05)",
        ".model guard D(Ron=20 Roff=100Meg Vfwd=.36)",
    ]
    for line in ladder:
        if line.startswith("Rsw"):
            lines.append(line)
        if re.match(r"R23[0-5] ", line):
            ref, a, d, value = line.split()
            index = int(ref[1:]) - 230
            factor = 1 + b * (-0.01 if index < sel or index == 5 else 0.01)
            lines.append(f"{ref} {a.replace('aux', 'aux5')} {d} {{{value}*{factor}}}")
    lines += [
        "Evzero vzero 0 z 0 1",
        "Vfive five 0 5",
        "Cmem trip 0 1n IC=0",
        "Rmem trip 0 1T",
        "Sq5 enable gin trip 0 onoff",
        "Rkill trip inhibit 1k",
        f"Ckill inhibit 0 {case.delay}n",
        f".param ampgain={100 * (1 + 0.005 * b)} ampoffset={60 * b}u cmpbias={2.5 * b}m",
        ".save V(trip) V(inhibit) V(ref) V(vzero) V(aux5) V(enable) V(bus) V(gin) I(Blim)",
    ]
    for i, rail in enumerate(rails.RAILS, 1):
        prefix = rail if rail.endswith("v3") else rail + "v"
        local = prefix + "_local"
        tap = prefix + "_tap"
        negative = rail[0] == "n"
        diff = f"{tap},{local}" if negative else f"{local},{tap}"
        low = local if negative else "gin"
        sense = f"filtered{i}"
        lines += [
            f"Bamp{i} sense{i} gin V=limit(V(z,gin)+(V({diff})+{{ampoffset}})*{{ampgain}},V({low},gin),V(aux5,gin)-.05)",
            f"Rdelay{i} sense{i} {sense} 1k",
            f"Cdelay{i} {sense} gin 5.305n",
        ]
        if negative:
            lines += [
                f"R{255 + i if i < 10 else 264} {sense} protected{i} 22k",
                f"D{45 + i if i < 10 else 54} gin protected{i} guard",
                f"Cstray{i} protected{i} gin 12p",
            ]
            sense = f"protected{i}"
        lines += [
            f"Bmargin{i} m{i} 0 V=V(ref,{sense})-{{cmpbias}}",
            f"Bcmp{i} oc{i} 0 V=if((V(resetn,gin)>3)&(V(m{i})<0),5,0)",
            f"Rprop{i} oc{i} setoc{i} 1k",
            f"Cprop{i} setoc{i} 0 .664n",
            f"Slatch{i} five trip setoc{i} 0 onoff",
            f".save V(m{i}) V(setoc{i})",
        ]
    return lines


def prepare(name: str) -> Path:
    """Build an independent copy of the rail step fixture and its local include."""
    case = CASES[name]
    rails.RUNS = RUNS
    rails.CASES[name] = rails.Case(
        lead_nh=case.nh,
        load_uf=case.uf,
        board_cap=case.board,
        fuse_mohm=case.fuse,
        edge_us=1,
        load_ma=case.demand,
    )
    path = rails.prepare(name)
    inc = path.with_name("supply.inc")
    circuit = inc.read_text()
    b = case.bias
    for pattern, replacement, count in [
        (
            r"^(Bstart\d+ .*?I=if\()([^,]+,\w+\)>[.\d]+),",
            r"\1(\2)&(V(inhibit)<2.5),",
            10,
        ),
        (r"^(Bctl\d+ .*?V=)(.*)$", r"\1if(V(inhibit)>2.5,0,\2)", 10),
        (r"^(R20\d .*?) 50m$", rf"\1 {50 * (1 + 0.01 * b)}m", 10),
        (r"^R252 .*", f"R252 aux5 div {40.2 * (1 - 0.01 * b)}k", 1),
        (r"^R253 .*", f"R253 div gin {10 * (1 + 0.01 * b)}k", 1),
        (r"(B35 .*?\.3,)5\)", rf"\g<1>{5 - case.spread * b})", 1),
    ]:
        circuit, n = re.subn(pattern, replacement, circuit, flags=re.MULTILINE)
        assert n == count, (pattern, n)
    if case.gate_command:
        # Block the negative current command whenever the power stage is disabled
        for u in (4, 6, 7, 13, 18):
            source = f"Bctl{u} cmd{u} 0 V=if("
            assert circuit.count(source) == 1
            circuit = circuit.replace(
                source + "V(inhibit)>2.5,",
                source + f"(V(ramp{u})<=.001)|(V(inhibit)>2.5),",
            )
    if case.soft_us:
        # Scale the current ceiling from each negative stage's own ramp
        for u in (4, 6, 7, 13, 18):
            slope = 0.15873 if u in (4, 6) else 0.25
            ceiling = f"1.18*limit(V(ramp{u})/{slope * case.soft_us / 1000},0,1)"
            circuit, count = re.subn(
                rf"^(Bctl{u} .*)1\.18\)\)$",
                rf"\g<1>{ceiling}))",
                circuit,
                flags=re.MULTILINE,
            )
            assert count == 1
    if case.knee != 0.38:
        circuit += f"\n.model negclamp D(Ron=40m Roff=10Meg Vfwd={case.knee})\n"
        circuit, count = re.subn(
            r"^(Dclamp\d+ rawn\w+ 0) SCH$", r"\1 negclamp", circuit, flags=re.MULTILINE
        )
        assert count == 5
    inc.write_text(circuit, encoding="ascii")
    body = (
        path.read_text()
        .split(".options")[0]
        .replace("cramp=100n", f"cramp={case.ramp}n")
    )
    body = body.replace("Rser=20m", f"Rser={case.esr}m")
    if case.weak:
        body = body.replace("vs=19.338", "vs=18.6").replace(
            "rscale=1 efactor=1", "rscale=1.02 efactor=.9"
        )
    body = re.sub(
        r"^V([pn]) cmd_.*$",
        rf"V\1 cmd_\1 0 PWL(0 0 251m 0 251.001m {case.demand}m 258m {case.demand}m 258.001m 0)",
        body,
        flags=re.MULTILINE,
    )
    lines = protection(case)
    if case.series:
        lines += [
            "Vbypass bypass 0 PWL(0 0 318m 0 318.01m 1)",
            ".model bypass_sw SW(Ron=5m Roff=1G Vt=.5 Vh=-.49)",
        ]
    for i, rail in enumerate(rails.RAILS):
        pair = rail[1:]
        if case.pair and pair != case.pair:
            body = re.sub(rf"^(C{rail}|B{rail}load) .*$", "", body, flags=re.MULTILINE)
            lines.append(f".save V(dut_{rail}) V(ret{pair}) I(R{200 + i})")
            continue
        if case.series:
            body = body.replace(f"C{rail} dut_{rail} ", f"C{rail} cap_{rail} ")
            body = body.replace(
                f"C{rail} ret{pair} dut_{rail} ", f"C{rail} ret{pair} cap_{rail} "
            )
            lines += [
                f"Rcharge{i} dut_{rail} cap_{rail} {case.series}",
                f"Scharge{i} dut_{rail} cap_{rail} bypass 0 bypass_sw",
            ]
        lines.append(f".save V(dut_{rail}) V(ret{pair}) I(R{200 + i}) I(C{rail})")
    if case.event == "return_open":
        body = body.replace("Lret3v3 ret3v3 0", "Lret3v3 ret3v3 link")
        body = body.replace(
            "Bn3v3load ret3v3 dut_n3v3 I=V", "Bn3v3load ret3v3 dut_n3v3 I=.1*V"
        )
        lines += [
            "Vlink close 0 PWL(0 5 254m 5 254.001m 0)",
            ".model wire SW(Ron=1m Roff=1G Vt=2.5 Vh=-2.4)",
            "Slink link 0 close 0 wire",
            "Cgap link 0 100p",
        ]
    if case.event in ("over_pos", "over_neg", "discharge", "fault40"):
        a, d = {
            "over_pos": ("dut_p3v3", "ret3v3"),
            "over_neg": ("ret3v3", "dut_n3v3"),
            "fault40": ("ret3v3", "dut_n3v3"),
            "discharge": ("dut_p15", "ret15"),
        }[case.event]
        r = (
            5
            if case.event == "discharge"
            else 3.3 / (1.2 * case.setting / 1000 - 0.025)
        )
        if case.event == "fault40":
            r = 220
        release = (
            f" 254.{case.pulse_us:03d}m 1 254.{case.pulse_us + 1:03d}m 0"
            if case.pulse_us
            else ""
        )
        lines += [
            "Vfault fault 0 PWL(0 0 254m 0 254.001m 1" + release + ")",
            f"Bfault {a} {d} I=V(fault)*V({a},{d})/{r}",
            ".save I(Bfault)",
        ]
    lines.append("Vgrid grid 0 PWL(0 0")
    for edge in (251, 254, 258):
        for i in range(2001):
            lines.append(f"+ {edge * 1000000 + 25 * i}n {i % 2}")
    lines += [
        "+ )",
        ".options plotwinsize=0 numdgt=15 method=gear threads=1",
        ".temp 27",
        f".tran 0 264m 180m {case.step}u uic",
        ".end",
    ]
    deck = body + "\n".join(lines) + "\n"
    if case.series:
        # Keep load steps and the line dip together after the bypass closes
        deck = re.sub(
            r"\b(251|254|258|264)(?=\.|m|\d{6}n)", lambda m: str(int(m[1]) + 80), deck
        )
        inc.write_text(
            circuit.replace("260", "340", 2)
            .replace("265m", "345m")
            .replace("265.1m", "345.1m"),
            encoding="ascii",
        )
    if case.event == "loaded":
        deck = deck.replace("0 0 331m 0 331.001m 25m", "0 25m")
    path.write_text(deck, encoding="ascii")
    path.with_suffix(".plt").write_bytes((HERE / "startup_faults.plt").read_bytes())
    return path


def run(path: Path) -> None:
    """Require a fresh complete log for every batch run."""
    log = path.with_suffix(".log")
    stamp = log.stat().st_mtime_ns if log.exists() else None
    subprocess.run(
        [str(Path(sys.argv[1]).resolve()), "-b", path.name],
        cwd=path.parent,
        check=True,
        timeout=480,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
    output = log.read_text(errors="replace")
    if (
        stamp == log.stat().st_mtime_ns
        or "Total elapsed time" not in output
        or re.search(
            r"failed|warning|error:|timestep too small|tolerance relaxed",
            output,
            re.IGNORECASE,
        )
    ):
        raise ValueError(f"Review {log}")
    print(f"Simulated {path}", flush=True)


if __name__ == "__main__":
    paths = [prepare(name) for name in (sys.argv[2:] or CASES)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run, paths))
