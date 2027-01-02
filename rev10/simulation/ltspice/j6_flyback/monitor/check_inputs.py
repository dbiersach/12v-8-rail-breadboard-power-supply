#!/usr/bin/env -S uv run python
"""Compare input series resistors for the Rev 10 J6 current monitors."""

import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
OUTPUTS = HERE.parent / "outputs"
RESISTORS = (0, 10, 47, 120)


def fixture(negative: bool, off: bool, ohms: int, shift: float) -> str:
    """Reference the negative monitor to R204.1 and the positive one to GND_IN."""
    ground = "local" if negative else "gin"
    board = "g" if negative else "0"
    plus, minus = ("tap", "local") if negative else ("local", "tap")
    return f"""
.include ../private/INA214.LIB
Vreturn gin {board} {shift}
Vaux aux gin {0 if off else 5}
Vmonitorref zero gin {0 if off else .996016}
Rplus {plus} probe4 {ohms or '1u'}
Rminus {minus} probe5 {ohms or '1u'}
Vp4 probe4 p4 0
Vp5 probe5 p5 0
Xmonitor p4 p5 aux {ground} sense zero INA214
Rmeter sense gin 10Meg
.save I(Vp4) I(Vp5) V(p4) V(p5) V(sense) V(gin) V(aux) V(zero) V(local) V(tap)
"""


def fault(name: str, ohms: int, shift: float = 0, temp: int = 27) -> Path:
    """Copy the protected J6 deck with its winding or external source."""
    source = (OUTPUTS / f"{name}_flyback_nom.cir").read_text(encoding="ascii")
    neg = name.startswith("n_")
    off = "_off" in name
    coil = "coil" in name
    ground = "local" if neg else "gin"
    end = "8m" if coil else ("4m" if off else "5m")
    start = "1u" if coil or off else "1.5m"
    b = re.sub(r"^(?:\.meas|\.save|Iblocal|Ibtap) .*\n", "", source, flags=re.M)
    b = b.split(".end")[0].replace(".temp 27", f".temp {temp}")
    b = b.replace(".include shut.inc", ".include ../../outputs/shut.inc")
    model = fixture(neg, off, ohms, shift)
    if temp != 27 or (neg and name in ("n_offfeed1", "n_wrong1", "n_feed1")):
        model = model.replace(
            f"Xmonitor p4 p5 aux {ground} sense zero INA214",
            f"Xpin4 {ground} p4 D_Z26V\nXpin5 {ground} p5 D_Z26V",
        )
    b += model
    for pin in (4, 5):
        b += f"""
.meas tran v{pin}min MIN V(p{pin},{ground}) FROM {start} TO {end}
.meas tran i{pin}max MAX abs(I(Vp{pin})) FROM {start} TO {end}
"""
    b += f"""
.meas tran vsmin MIN V(aux,{ground}) FROM {start} TO {end}
.meas tran refmin MIN V(zero,{ground}) FROM {start} TO {end}
.meas tran imax MAX abs(I(Rshunt)) FROM {start} TO {end}
.save I(Rshunt)
.end
"""
    path = RUNS / f"test_{name}_{ohms}r_{temp}c_{round(shift*1000)}mv.cir"
    path.write_text(b, encoding="ascii")
    return path


def run(path: Path) -> dict:
    """Check that every requested measurement completes."""
    log = path.with_suffix(".log")
    before = log.stat().st_mtime_ns if log.exists() else None
    subprocess.run(
        [str(Path(sys.argv[1]).resolve(strict=True)), "-b", path.name],
        cwd=RUNS, check=True, timeout=160, creationflags=subprocess.CREATE_NO_WINDOW,
    )
    text = log.read_text(encoding="latin1")
    if log.stat().st_mtime_ns == before or "Total elapsed time" not in text:
        raise RuntimeError(f"Incomplete {log}")
    values = dict(re.findall(r"^(\w+): .*?=([-+.eE\d]+) FROM", text, re.M))
    values.update(re.findall(r"^(\w+): .*?=([-+.eE\d]+) at ", text, re.M | re.I))
    expected = set(re.findall(r"^\.meas tran (\w+)", path.read_text(), re.M))
    if "stepping succeeded in finding the operating point." in text:
        text = re.sub(r"^(Direct Newton iteration|Gmin stepping) failed to find operating point.*$", "", text, flags=re.M)
    # Report initialization relaxation separately when it ends before one picosecond
    relax = re.findall(r"Warning: Simulation tolerance relaxed .*? to (\S+) seconds", text)
    if relax and max(map(float, relax)) < 1e-12:
        text = re.sub(r"^Warning: Simulation tolerance relaxed.*$", "", text, flags=re.M)
    if expected - values.keys() or re.search("error|fail|warning", text, re.I):
        raise RuntimeError(f"Check {log}")
    return {"deck": path.name, "initial_relaxations": len(relax), **values}


def accuracy(neg: bool, ohms: int, shunt: int = 50) -> Path:
    """Check all four SW2 settings with a 1 mA per microsecond current ramp."""
    path = RUNS / f"{'n' if neg else 'p'}_ramp_{ohms}r_{shunt}m.cir"
    b = "* Rev 10 J6 current monitor ramp\n"
    if neg:
        b += "Vlocal g local 3.338\nVreg local 0 0\nIload g tap PWL(0 0 150u 0 850u 700m)\n"
    else:
        b += "Vreg local 0 3.329\nIload tap 0 PWL(0 0 150u 0 850u 700m)\n"
    b += f"Rshunt local tap {shunt}m\n" + fixture(neg, False, ohms, 0)
    b += """.options plotwinsize=0 method=gear threads=1
.temp 27
.tran 0 850u 0 100n
.meas tran idle AVG V(sense,gin) FROM 100u TO 145u
.meas tran active AVG V(sense,gin) FROM 649u TO 651u
.save I(Iload)
"""
    for ma, v in [(25, 1.131274), (50, 1.266407), (100, 1.531069), (500, 3.698857)]:
        b += f".meas tran range{ma} FIND I(Iload) WHEN V(sense,gin)={v} RISE=1 TD=150u\n"
    path.write_text(b + ".end\n", encoding="ascii")
    return path


def main() -> None:
    """Run the fault paths separately from the gain and timing check."""
    RUNS.mkdir(exist_ok=True)
    group = sys.argv[2]
    cases = []
    if group == "ramp":
        for negative in (False, True):
            for r in RESISTORS:
                cases.append(accuracy(negative, r))
            cases.append(accuracy(negative, 120, 56))
            cases.append(accuracy(negative, 47, 52))
    elif group == "powered":
        for side in ("p", "n"):
            for mode in ("wrong1", "feed1"):
                for r in (0, 47):
                    cases.append(fault(f"{side}_{mode}", r))
    elif group == "fault":
        for name in ("p_coil", "p_offwrong1", "n_coil", "n_offwrong1", "n_offfeed1"):
            for r in RESISTORS:
                cases.append(fault(name, r))
    elif group == "temperature":
        for name in ("p_coil", "p_offwrong1"):
            for r in RESISTORS:
                cases.append(fault(name, r, .05, 75))
                cases.append(fault(name, r, .05, 0))
    else:
        raise ValueError(group)
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(run, cases))
    output = HERE / f"{group}.csv"
    with output.open("w", encoding="ascii", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} rows to {output}")


if __name__ == "__main__":
    main()
