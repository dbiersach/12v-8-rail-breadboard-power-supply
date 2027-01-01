#!/usr/bin/env -S uv run python
"""Resolve the first two microseconds of J6.3 isolation with a finite clamp response."""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from check_outputs import save

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "protection"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from measure_faults import read_traces
from protected_outputs import RUNS, source


def prepare(nf: int, ns: int, ma: int, high: bool, step: int) -> Path:
    """Begin when the bilateral switch opens into the generating winding."""
    name = f"cut_{nf}n_{ns}ns_{ma}m_{int(high)}_{step}ps"
    path = RUNS / "cutoff" / f"{name}.cir"
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(
        f"""* Rev 10 J6.3 protection study, J6.2 remote return at zero
Vemf emf 0 4.2
Lmotor emf jack 1m Rser=3.01 ic={ma}m
Cport jack 0 {nf}n Rser=50m ic=3.34
Brequest request 0 V=limit((V(jack)-{3.3 * 1.03 * (1.005 if high else 1)})/.09,0,1)
Rresponse request drive 1k
Cresponse drive 0 {ns}p ic=0
Bdump jack 0 I=V(drive)
.save V(jack) I(Lmotor) I(Bdump)
.options plotwinsize=0 numdgt=15 method=trap reltol=.0001 threads=1
.temp 27
.tran 0 2u 0 {step}p uic
.end
""",
        encoding="ascii",
    )
    return path


def measure(path: Path) -> dict:
    """Check convergence with half the maximum time step."""
    traces = read_traces(path.with_suffix(".raw"))
    assert abs(traces["time"][-1] - 2e-6) < 1e-12
    return {
        "deck": path.name,
        "peak_V": round(float(max(traces["V(jack)"])), 6),
        "peak_dump_A": round(float(max(traces["I(Bdump)"])), 6),
    }


if __name__ == "__main__":
    jobs = [
        prepare(nf, ns, ma, high, step)
        for nf in (1, 47, 220, 470)
        for ns in (10, 50)
        for ma, high in ((63, False), (250, True))
        for step in (100, 50)
    ]
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(source.run, jobs))
    rows = [measure(path) for path in jobs]
    save("cutoff.csv", rows)
    assert (
        max(
            abs(a["peak_V"] - b["peak_V"])
            for a, b in zip(rows[::2], rows[1::2], strict=True)
        )
        < 0.001
    )
