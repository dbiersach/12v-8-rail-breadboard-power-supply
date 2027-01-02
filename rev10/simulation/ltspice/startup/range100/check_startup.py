#!/usr/bin/env -S uv run python
"""Check Rev 10 capacitor charging with the fitted SW2 selector at 100 mA."""

import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
SOURCE = HERE.parent / "slew"
RAILS = ("p15", "p12", "p5", "p3v3", "n3v3", "n5", "n12", "n15", "p9", "n9")
TRIP = (HERE.parents[1] / "trip.cir").read_text(encoding="ascii")
# The selector and sensor outputs use a shared ideal 5 V reference in both studies
LADDER = TRIP[TRIP.index("Vaux aux "):TRIP.index("* Manual reset")].strip()


def monitor(rail: str, node: str, window: str) -> str:
    """Apply the negative input protection and measure time over threshold."""
    net = ""
    if rail.startswith("n"):
        net = f"""
Rguard{rail} {node} cmp{rail} 22k
Dguard{rail} 0 cmp{rail} guard
Cguard{rail} cmp{rail} 0 12p IC=.996016
"""
        node = f"cmp{rail}"
    return net + f"""
.save V({node})
.meas tran cmp_{rail} MAX V({node}) {window}
.meas tran above_{rail} INTEG (if(V({node})>V(ref),1,0)) {window}
.meas tran above50_{rail} INTEG (if(V({node})>1.266407,1,0)) {window}
"""


def build(source: Path, name: str, capacitance: float, load: int, fast: bool = False) -> Path:
    """Copy an averaged ten-rail deck or one TI switching deck for startup."""
    ti = source.parent.name == "ti"
    window = "FROM 100u TO 2m" if ti else "FROM 180m TO 275m"
    b = source.read_text(encoding="ascii").split(".end")[0]
    b = re.sub(r"^\.meas .*\n|^\.save .*\n", "", b, flags=re.M)
    # Keep the simulated selector isolated from the averaged board's AUX5 load
    selector = LADDER.replace("R252 ", "Rcopy252 ").replace("R253 ", "Rcopy253 ")
    selector = re.sub(r"\bdiv\b", "divcopy", selector)
    if not ti:
        selector = re.sub(r"\baux\b", "selector_supply", selector)
        name = "sw2_" + name
    b += f"""
.param sel=3 vcc=5
{selector}
.model guard D(Ron=20 Roff=100Meg Vfwd=.36)
.save V(ref) V(vzero)
.meas tran threshold AVG V(ref) {window}
.meas tran zero AVG V(vzero) {window}
"""
    if ti:
        rail = "n15" if name.startswith("u4") else "n12"
        b = re.sub(r"^Bload ret out .*\n", "", b, flags=re.M)
        b, count = re.subn(r"^Cext ret out [\d.]+u ", f"Cext ret out {capacitance}u ", b, flags=re.M)
        assert count == 1
        b += f"Bfixture ret out I={load}m*tanh(V(ret,out)/.5)\n"
        b += f".save I(Rshunt) V(out) V(ret)\n.meas tran peak_{rail} MAX (-I(Rshunt)) {window}\n"
        b += monitor(rail, "filtmon", window)
    else:
        b, count = re.subn(r"^(Cext\S+ \S+ \S+ )10u Rser=20m", rf"\g<1>{capacitance}u Rser=20m", b, flags=re.M)
        assert count == 10
        b, count = re.subn(r"^(Bfixture\S+ \S+ \S+ I=)0m", rf"\g<1>{load}m", b, flags=re.M)
        assert count == 10
        if fast:
            b = b.replace(",250u)", ",312.5u)").replace("capfactor=1", "capfactor=.5")
        if name.endswith("_fine"):
            b = b.replace("275m 0 1u uic", "275m 0 250n uic")
        for index, rail in enumerate(RAILS):
            sign = "-" if rail.startswith("n") else ""
            node = rail + ("_out" if rail.endswith("v3") else "v_out")
            ret = "ret" + rail[1:]
            b += f".save V({node}) V({ret})\n"
            b += f".meas tran end_{rail} AVG ({sign}V({node},{ret})) FROM 271m TO 275m\n"
            b += f".save I(R20{index})\n.meas tran peak_{rail} MAX ({sign}I(R20{index})) {window}\n"
            b += monitor(rail, f"filtered{rail}", window)
    path = RUNS / f"{name}.cir"
    for include in re.findall(r"^\.include (.*)", b, re.M):
        if not (path.parent / include).is_file():
            raise FileNotFoundError(include)
    deck = f"* Rev 10 SW2 100 mA | {name}\n" + b + ".end\n"
    if sys.argv[1] == "tables":
        if path.read_text(encoding="ascii") != deck:
            raise ValueError(f"Deck and log require a new run for {path}")
    else:
        path.write_text(deck, encoding="ascii")
    trace = "cmpn12" if name.startswith("u6") else "cmpn15"
    axis = "0,0.0002,0.002" if ti else "0.2,0.005,0.25"
    path.with_suffix(".plt").write_text(
        f"""[Transient Analysis]
{{
   Npanes: 1
   {{
      traces: 2 {{1,0,"V({trace})"}} {{2,0,"V(ref)"}}
      X: (' ',0,{axis})
      Y[0]: (' ',0,0.9,0.1,1.8)
      Y[1]: (' ',0,0,1,5)
      Volts: (' ',0,0,0.9,0.1,1.8)
      Log: 0 0 0
      GridStyle: 1
   }}
}}
""",
        encoding="ascii",
    )
    return path


def simulate(path: Path) -> None:
    """Require a fresh batch log for each case."""
    log = path.with_suffix(".log")
    before = log.stat().st_mtime_ns if log.exists() else None
    subprocess.run(
        [str(Path(sys.argv[1]).resolve(strict=True)), "-b", path.name],
        cwd=RUNS, check=True, creationflags=subprocess.CREATE_NO_WINDOW, timeout=300,
    )
    if before == log.stat().st_mtime_ns:
        raise RuntimeError(f"Stale log {log}")


def rows_for(path: Path) -> list[dict]:
    """Read LTspice measurements without inferring a physical latch event."""
    s = path.with_suffix(".log").read_text(encoding="latin1")
    if "Total elapsed time" not in s or re.search("fail|error|warning", s, re.I):
        raise RuntimeError(f"Check {path}")
    x = {k: float(v) for k, v in re.findall(r"^(\w+): .*?=([-+.eE\d]+) FROM", s, re.M)}
    names = set(re.findall(r"^\.meas tran (\w+)", path.read_text(), re.M))
    if names - x.keys() or abs(x["threshold"] - 1.531069) > .00001:
        raise ValueError(path)
    rows = []
    for rail in RAILS:
        if "cmp_" + rail not in x:
            continue
        if path.name.startswith("sw2_"):
            target = float(rail[1:].replace("v", "."))
            if abs(x["end_" + rail] / target - 1) > .05:
                raise ValueError(f"Check final voltage on {rail} in {path}")
        rows.append(dict(
            deck=path.name,
            rail=rail.replace("n", "-").replace("p", "+").replace("v", "."),
            threshold_V=round(x["threshold"], 7),
            shunt_peak_mA=round(1000 * x["peak_" + rail], 4),
            comparator_peak_V=round(x["cmp_" + rail], 7),
            equivalent_mA=round(200 * (x["cmp_" + rail] - x["zero"]), 4),
            over100_us=round(1e6 * x["above_" + rail], 4),
            over50_us=round(1e6 * x["above50_" + rail], 4),
        ))
    assert len(rows) == (1 if path.name.startswith("u") else 10)
    return rows


def main() -> None:
    """Run the selected family and save one row per rail and load case."""
    RUNS.mkdir(exist_ok=True)
    kind = sys.argv[2]
    decks = []
    if kind == "ti":
        for u in ("u4", "u6"):
            for uf, ma in [(10, 0), (10, 20), (10, 40), (10, 80), (22, 0), (12, 20)]:
                name = f"{u}_{uf}u_{ma}m".replace(".", "p")
                decks.append(build(SOURCE / "ti" / f"{u}_open.cir", name, uf, ma))
        decks.append(build(SOURCE / "ti/u4_fine.cir", "u4_10u_0m_fine", 10, 0))
    elif kind == "corners":
        for u in ("u4", "u6"):
            for uf, ma in [(10, 0), (10, 20), (10, 40), (12, 20), (12, 40)]:
                name = f"{u}_half_{uf}u_{ma}m"
                decks.append(build(SOURCE / "ti" / f"{u}_corner.cir", name, uf, ma))
            decks.append(build(SOURCE / "ti" / f"{u}_open.cir", f"{u}_12u_40m", 12, 40))
    elif kind == "averaged":
        src = SOURCE / "averaged/fitted.cir"
        for uf in (1, 4.7, 10, 22):
            for ma in (0, 20, 40, 80, 100):
                name = f"all_{uf}u_{ma}m".replace(".", "p")
                decks.append(build(src, name, uf, ma))
        for uf, ma in [(1.2, 40), (5.64, 0), (5.64, 20), (12, 20), (12, 40), (12, 80)]:
            name = f"stress_{uf}u_{ma}m".replace(".", "p")
            decks.append(build(src, name, uf, ma, True))
        decks.append(build(src, "all_10u_0m_fine", 10, 0))
    else:
        raise ValueError("Choose averaged, ti or corners")
    if sys.argv[1] != "tables":
        with ThreadPoolExecutor(4) as pool:
            list(pool.map(simulate, decks))
    rows = [row for p in decks for row in rows_for(p)]
    output = HERE / f"{kind}.csv"
    with output.open("w", encoding="ascii", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} measurements to {output}")


if __name__ == "__main__":
    main()
