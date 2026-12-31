#!/usr/bin/env -S uv run python
"""Build Rev 10 single-channel switching fixtures and run LTspice in batch."""

import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIVATE = HERE / "private"
RUNS = HERE / "runs"
TI_HASH = "e5603e2d4f1b6a4a18cf6f06a82298dbcaa9fe9b0166fdfe4bcdf3e33f4ca804"

# Signed label, divider top and bottom (ohms), EN top (kOhm), reservoir count
RAILS = {
    4: (-15, 140200, 10000, 100, 5),
    6: (-12, 110000, 10000, 82, 5),
    3: (15, 123000, 5100, 100, 4),
    5: (12, 92500, 4870, 82, 4),
    17: (9, 140200, 10000, 82, 4),
    18: (-9, 140200, 10000, 82, 4),
    1: (5, 73200, 10000, 52.3, 3),
    7: (-5, 73200, 10000, 52.3, 4),
    2: (3.3, 23700, 5100, 40.2, 3),
    13: (-3.3, 180, 39, 40.2, 4),
}
# Capacitance fraction, maximum step (ns), bead inductance (nH)
CASES = {
    "base": (0.5, 10, 350),
    "fine": (0.5, 5, 350),
    "full": (1, 10, 350),
    "dcr": (0.5, 10, 0),
}
GAIN_CASES = {"low_gain": 0.5, "high_gain": 2.0}


def prepare_ti() -> None:
    """Check the TI release and normalize the two PSpice expression forms."""
    with zipfile.ZipFile(PRIVATE / "SNVMBF3A.zip") as archive:
        raw = archive.read(
            next(
                name
                for name in archive.namelist()
                if name.upper().endswith("LM76003_TRANS.LIB")
            )
        )
    if sha256(raw).hexdigest() != TI_HASH:
        raise ValueError("Review TI library revision and pin order")
    source = raw.replace(b"0 .5", b"0.5").replace(b"4*FASTSS))}", b"4*FASTSS)})")
    (PRIVATE / "lm76003.lib").write_bytes(source)


def plot_settings(label: float, stop: str) -> str:
    """Show differential socket voltage, switch voltage and winding current."""
    axis = f"('m',1,0,0.0005,{float(stop[:-1]) * 1e-3})"
    low, high = label - 0.4, label + 0.4
    return f"""[Transient Analysis]
{{
   Npanes: 3
   {{
      traces: 1 {{1,0,"V(out,ret)"}}
      X: {axis}
      Y[0]: (' ',3,{low},0.1,{high})
      Y[1]: (' ',0,0,1,5)
      Volts: (' ',0,0,3,{low},0.1,{high})
   }}
   {{
      traces: 1 {{2,0,"V(sw)"}}
      X: {axis}
      Y[0]: (' ',0,-5,5,40)
      Y[1]: (' ',0,0,1,5)
      Volts: (' ',0,0,0,-5,5,40)
   }}
   {{
      traces: 1 {{3,0,"I(Lcoil)"}}
      X: {axis}
      Y[0]: (' ',1,-1,0.5,2)
      Y[1]: (' ',0,0,1,5)
      Amps: (' ',0,0,1,-1,0.5,2)
   }}
}}
"""


def build_deck(u: int, case: str) -> Path:
    """Use simulator zero at the IC ground so the TI VCC model floats with the rail."""
    label, top, bottom, en, count = RAILS[u]
    ti = u in (4, 6)
    inv = label < 0
    board, raw = ("g", "0") if inv else ("0", "g")
    cap, step, bead = CASES["base" if case in GAIN_CASES else case]
    vref = 1.006 if ti else 0.6
    target = vref * (1 + top / bottom)
    voltage = -target if inv else target
    vin = 19 + target if inv else 19
    inductance, dcr = (15, 45) if abs(label) >= 9 else (10, 30)
    led = 10000 if abs(label) >= 9 else (2000 if abs(label) == 5 else 1000)
    protection = {3: 90, 1: 28}.get(u, 153)

    def ferrite(name: str, start: str, end: str) -> str:
        """Use the resistance alone in the zero-inductance sensitivity case."""
        if not bead:
            return f"R{name} {start} {end} 25m"
        return f"L{name} {start} {end} {bead}n Rser=25m"

    second = ferrite("extra", "tp6", "local") if u == 3 else ""
    output = "tp6" if u == 3 else "local"
    load = "ret out" if inv else "out ret"
    led_nodes = (board, "local") if inv else ("local", board)
    controller = (
        """\
.include ../private/lm76003.lib
Cboot boot sw 470n ic=3.15
Cvcc vcc 0 2.2u ic=3.15
Xreg 0 0 0 0 boot en fb nc0 nc1 nc2 nc3 nc4 nc5 nc6 0 0 0 0 pg bus bus bus rt ss sw sw sw sw sw vcc vcc LM76003_TRANS MODE=1"""
        if ti
        else f""".param gain={GAIN_CASES.get(case, 1)}
.include ../peak_pwm.inc"""
    )
    if ti:
        pulse = "1m 25m 1.01m 250m 1.6m 250m 1.61m 500m 2.2m 500m 2.21m 25m"
        stop, window, options = "2.8m", "2.10m TO 2.20m", "reltol=0.003 trtol=7"
        if u == 4 and case == "full":
            pulse = "1.6m 25m 1.61m 250m 2.2m 250m 2.21m 500m 2.8m 500m 2.81m 25m"
            stop, window = "3.4m", "2.70m TO 2.80m"
    else:
        pulse = "3m 25m 3.01m 250m 6m 250m 6.01m 500m 9m 500m 9.01m 25m"
        stop, window, options = "12m", "8.90m TO 9m", "reltol=0.001 trtol=1"
    deck = f"""* Rev 10 U{u} {label:+g} V {case} with converter ground at zero
Vbus src {board} 19
Rin src bus 50m
Cin bus {board} {10 * cap}u Rser=5m ic=19
Cloc bus 0 {10.22 * cap}u Rser=5m ic={vin}
Rtop g fb {top}
Rbottom fb 0 {bottom}
Ren bus en {en}k
Rlow en 0 10k
{controller}
Lcoil sw g {inductance}u Rser={dcr}m
Cbank g 0 {22 * count * cap}u Rser=3m ic={target}
{ferrite("bead", raw, "filt")}
Cfilter filt {board} {22 * cap}u Rser=5m ic={voltage}
Rprotection filt {output} {protection}m
{second}
Cload local {board} {22 * cap}u Rser=5m ic={voltage}
Rled {led_nodes[0]} led {led}
Dled led {led_nodes[1]} green
.model green D(Ron=50 Roff=1G Vfwd=2.1)
Rshunt local tap 50m
Rcontact tap out 20m
Rreturn ret {board} 35m
Iload {load} PWL(0 25m {pulse})
.options plotwinsize=0 numdgt=8 method=trap threads=1 {options} abstol=1n vntol=10u
.temp 27
.tran 0 {stop} 0 {step}n uic
.save V(g) V(sw) V(out) V(ret) V(bus) I(Lcoil) I(Vbus)
.meas tran highload AVG V(out,ret) FROM {window}
.meas tran highpp PP V(out,ret) FROM {window}
.end
"""
    path = RUNS / f"u{u}_{case}.cir"
    if not path.exists() or path.read_text(encoding="ascii") != deck:
        path.write_text(deck, encoding="ascii")
    path.with_suffix(".plt").write_text(plot_settings(label, stop), encoding="ascii")
    return path


def simulate(path: Path) -> None:
    """Require a complete run and both independent LTspice measurements."""
    executable = Path(sys.argv[1]).resolve(strict=True)
    result = subprocess.run(
        [str(executable), "-b", path.name],
        cwd=path.parent,
        creationflags=subprocess.CREATE_NO_WINDOW,
        check=False,
        timeout=480,
    )
    log = path.with_suffix(".log").read_text(encoding="latin1")
    if (
        result.returncode
        or "highpp:" not in log
        or "highload:" not in log
        or "FAIL" in log.upper()
    ):
        raise RuntimeError(f"Check {path.with_suffix('.log')}\n{log[-500:]}")
    print(path.stem, log.strip().splitlines()[-1], flush=True)


if __name__ == "__main__":
    RUNS.mkdir(exist_ok=True)
    group = sys.argv[2]
    if group in ("ti", "all"):
        prepare_ti()
    paths = [
        build_deck(u, case)
        for case in (sys.argv[3:] or [*CASES, *GAIN_CASES])
        for u in RAILS
        if (group == "all" or group == ("ti" if u in (4, 6) else "proxy"))
        and not (u in (4, 6) and case in GAIN_CASES)
    ]
    if not paths:
        raise ValueError("Select ti, proxy or all")
    print(f"Saved {len(paths)} decks in {RUNS}", flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(simulate, paths))
