#!/usr/bin/env -S uv run python
"""Build independent Rev 10 LTspice decks for voltage and shunt current tests."""

import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIMULATION = HERE.parents[1]
RUNS = HERE / "runs"
RAILS = ("p15", "p12", "p5", "p3v3", "n3v3", "n5", "n12", "n15", "p9", "n9")


@dataclass(frozen=True)
class Case:
    """Independent changes from the ten resistive loads."""

    line: float = 18.6
    board_cap: float = 1
    fuse_mohm: int = 78
    cable_ohm: float = 0.1
    lead_nh: int = 100
    load_uf: float = 1
    edge_us: int = 10
    step_us: float = 1
    load_ma: int = 500
    current_sink: bool = False
    dense: bool = False


CASES = {
    "steady_line": Case(line=19.338),
    "base": Case(),
    "fine": Case(step_us=0.25),
    "half_cap": Case(board_cap=0.5),
    "series": Case(fuse_mohm=153),
    "fast": Case(edge_us=1, step_us=0.25),
    "long_lead": Case(lead_nh=500, edge_us=1, step_us=0.25),
    "bulk": Case(lead_nh=500, edge_us=1, step_us=0.25, load_uf=10),
    "long_dense": Case(lead_nh=500, edge_us=1, step_us=0.25, dense=True),
    "light": Case(load_ma=50),
    "long_slow": Case(lead_nh=500, step_us=0.25),
    "long_100": Case(lead_nh=500, edge_us=1, load_ma=100, step_us=0.25),
    "long_250": Case(lead_nh=500, edge_us=1, load_ma=250, step_us=0.25),
    "short_bulk": Case(edge_us=1, load_uf=10, step_us=0.25),
    "current": Case(current_sink=True),
    "combined": Case(
        board_cap=0.5,
        fuse_mohm=153,
        cable_ohm=0.2,
        lead_nh=500,
        edge_us=1,
        step_us=0.25,
        current_sink=True,
    ),
}


def prepare(name: str) -> Path:
    """Copy the supply and thermal probes, then add independent load networks."""
    case = CASES[name]
    folder = RUNS / name
    folder.mkdir(parents=True, exist_ok=True)
    circuit = (HERE.parent / "supply.inc").read_text()
    circuit, count = re.subn(
        r"^(RF\d+x .*?) 78m$", rf"\1 {case.fuse_mohm}m", circuit, flags=re.MULTILINE
    )
    assert count == 8
    circuit, count = re.subn(r"^Bdraw[46] .*?$", "", circuit, flags=re.MULTILINE)
    assert count == 2
    loss = (SIMULATION / "lm76003/loss.inc").read_text()
    circuit += "\n.param bias_a=7m curve_scale=1\n" + loss
    (folder / "supply.inc").write_text(circuit, encoding="ascii")
    template = (SIMULATION / "thermal/plugtyp.cir").read_text()
    header = template.split(".include")[0].splitlines()[2:]
    body = "\n".join(header).replace("capfactor=1", f"capfactor={case.board_cap}")
    body = body.replace("vline=19.338", f"vline={case.line}")
    body = body.replace("cable_r=.100", f"cable_r={case.cable_ohm}")
    lines = [f"* Rev 10 rail steps / {name} / TP4 is 0", body, ".include supply.inc"]
    for pair in ("15", "12", "9", "5", "3v3"):
        resistance = 10 if pair == "3v3" else 35
        lines.append(f"Lret{pair} ret{pair} 0 {case.lead_nh}n Rser={resistance}m")
    for sign, start, release in [("p", 255, 268), ("n", 257, 271)]:
        lines.append(
            f"V{sign} cmd_{sign} 0 PWL(0 0 251m 0 252m 25m {start}m 25m "
            f"{1000 * start + case.edge_us}u {case.load_ma}m {release}m "
            f"{case.load_ma}m {1000 * release + case.edge_us}u 25m)"
        )
    save = []
    for index, rail in enumerate(RAILS):
        pair = rail[1:]
        remote = f"dut_{rail}"
        output = rail + ("_out" if pair == "3v3" else "v_out")
        positive = rail.startswith("p")
        a, b = (remote, f"ret{pair}") if positive else (f"ret{pair}", remote)
        demand = f"V(cmd_{rail[0]})"
        if not case.current_sink:
            demand += f"*V({a},{b})/{pair.replace('v', '.')}"
        lines.extend(
            [
                f"L{rail} {output} {remote} {case.lead_nh}n",
                f"C{rail} {a} {b} {case.load_uf}u Rser=20m",
                f"B{rail}load {a} {b} I={demand}",
            ]
        )
        save.extend([f"V({remote})", f"I(R{200 + index})"])
    # PWL breakpoints test time resolution around all four load edges
    if case.dense:
        lines.append("Vgrid grid 0 PWL(0 0")
        for edge in (255, 257, 268, 271):
            for i in range(2401):
                lines.append(f"+ {edge * 1000000 + 25 * i}n {i % 2}")
        lines.append("+ )")
    probes = [
        line
        for line in template.splitlines()
        if line.startswith(".save")
        or re.match(r"^\.meas tran (heat_|Pjack |Ijack |bias_V )", line)
    ]
    lines.extend(
        [
            ".options plotwinsize=0 numdgt=15 method=gear threads=2",
            ".temp 27",
            f".tran 0 275m 250m {case.step_us}u uic",
            ".save " + " ".join(save),
        ]
    )
    # LTspice numbers saved samples and .meas windows from 250 ms
    lines.extend(line.replace("274m TO 275m", "14m TO 15m") for line in probes)
    lines.append(".end")
    path = folder / f"{name}.cir"
    path.write_text("\n".join(lines) + "\n", encoding="ascii")
    path.with_suffix(".plt").write_bytes((HERE / "rail_steps.plt").read_bytes())
    return path


def run(name: str) -> None:
    """Reject stale logs and solver failures."""
    path = prepare(name)
    log = path.with_suffix(".log")
    previous = log.stat().st_mtime_ns if log.exists() else None
    subprocess.run(
        [str(Path(sys.argv[1]).resolve()), "-b", path.name],
        cwd=path.parent,
        check=True,
        timeout=480,
        creationflags=subprocess.CREATE_NO_WINDOW,
    )
    text = log.read_text(errors="replace")
    if (
        log.stat().st_mtime_ns == previous
        or "Total elapsed time" not in text
        or re.search(
            "failed|warning|error:|timestep too small|tolerance relaxed",
            text,
            re.IGNORECASE,
        )
    ):
        raise ValueError(f"Review {log}")
    print(f"Simulated {path}", flush=True)


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as workers:
        list(workers.map(run, sys.argv[2:] or CASES))
