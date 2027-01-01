#!/usr/bin/env -S uv run python
"""Compare the protected jack path with direct bypassing at the J6 switching frequency."""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "protection"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import switching_check as switch
from check_outputs import save
from measure_faults import read_traces
from protected_outputs import RUNS, source


def build(u: int, mode: str, fine: bool) -> Path:
    """Copy the routed switching deck and place the extra resistance in each branch."""
    case = "ripple"
    source.rails.CASES[case] = source.rails.Case(lead_nh=50, load_uf=10, edge_us=1)
    switch.RUNS = RUNS
    switch.compare_paths.RUNS = RUNS / "switching"
    copy = switch.prepare(u, case, "fine" if fine else "base")
    d = copy.read_text().replace(
        "../../../../switching/peak_pwm.inc", "../../../../../switching/peak_pwm.inc"
    )
    path = copy.with_name(f"{copy.stem}_{mode}.cir")
    if mode != "direct":
        sign = 1 if u == 2 else -1
        res = 40 if mode == "lossy" else 10
        v = "3.329411765" if u == 2 else "-3.338461538"
        anode, cathode = ("ret", "jack") if u == 2 else ("jack", "ret")
        d = d.replace(
            "Rser=20m ic=",
            "Rser=15m ic=" if mode in ("low_esr", "buffer") else "Rser=25m ic=",
        )
        d = d.replace(
            "Bload dut ret I=V(demand)*V(dut,ret)/3.3",
            f"Rpath dut jack {res}m\nCjack jack ret 1n Rser=50m ic={v}\n"
            f"Dfly {anode} {cathode} free\n.model free D(Ron=40m Roff=10Meg Vfwd=.38)\n"
            f"Bdump {cathode} {anode} I=limit(({sign}*V(jack,ret)-3.4122)/.09,0,1)\n"
            ".save V(jack) I(Bdump)\nBload jack ret I=V(demand)*V(jack,ret)/3.3",
        )
        if mode == "buffer":
            d = d.replace("Cjack jack ret 1n", "Cjack jack ret 220n").replace(
                "3.4122", "3.399"
            )
        d = d.replace("V(dut,ret)", "V(jack,ret)")
    path.write_text(d, encoding="ascii")
    return path


def measure(path: Path) -> dict:
    """Estimate the coherent 500 kHz voltage over 40 cycles of each plateau."""
    u, res, mode = path.stem.split("_", 2)
    data = read_traces(path.with_suffix(".raw"))
    t = data["time"]
    v = data["V(dut)" if mode == "direct" else "V(jack)"] - data["V(ret)"]
    assert abs(t[-1] - 0.005) < 1e-8
    values = []
    for end in (0.003, 0.004, 0.005):
        ts = end - 80e-6 + np.arange(40 * 256) * (2e-6 / 256)
        y = np.interp(ts, t, v)
        x = np.linspace(-1, 1, len(ts))
        phase = (y - np.polyval(np.polyfit(x, y, 3), x)).reshape(40, 256).mean(0)
        values.append(4e6 * abs(np.fft.rfft(phase)[1]) / 256)
    return {
        "deck": path.name,
        "converter": u,
        "step_ns": 5 if res == "fine" else 10,
        "mode": mode,
        "peak_error_pct": round(100 * np.max(abs(abs(v[t >= 0.0029]) / 3.3 - 1)), 5),
        "fundamental_uVpp": round(max(values), 4),
        "dump_peak_mA": round(1000 * max(data["I(Bdump)"]), 6)
        if mode != "direct"
        else "",
    }


if __name__ == "__main__":
    paths = [
        build(u, m, f)
        for u in (2, 13)
        for m in ("direct", "target", "lossy", "low_esr", "buffer")
        for f in (False, True)
    ]
    with ThreadPoolExecutor(2) as pool:
        if sys.argv[1] != "tables":
            list(pool.map(source.run, paths))
    save("ripple.csv", [measure(p) for p in paths])
