#!/usr/bin/env -S uv run python
"""Screen Rev 10 startup under load and a reverse-current fault in LTspice."""

import csv
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
BASE = HERE.parent
SWITCHING = BASE / "switching"
sys.path.insert(0, str(SWITCHING / "resistance"))
from compare_paths import make_copy

SS34 = (
    ".model MDD_SS34 D(Is=2.4u N=1.14 Rs=0.044 Cjo=1.4n Vj=0.6 M=0.5 "
    "Eg=0.69 Xti=2 Bv=40 Ibv=0.5m Tnom=25)"
)


def j6_protection(model: str) -> str:
    """Put the J6 fuses between the clamps and the socket in the startup model."""
    for index, stage, rail, filtered in [(3, 2, "p3v3", "f33"), (4, 13, "n3v3", "nf33")]:
        fuse = f"RF{stage}x {filtered} {rail}_local 78m"
        lead = f"Rw{index} {rail}_tap {rail}_out 50m"
        assert model.count(fuse) == model.count(lead) == 1
        model = model.replace(fuse, f"Vjoin{index} {filtered} {rail}_local 0")
        model = model.replace(
            lead,
            f"Rtrace{index} {rail}_tap {rail}_cl 12m\n"
            f"RF{stage}x {rail}_cl {rail}_fused 78m\n"
            f"Rw{index} {rail}_fused {rail}_out 47m",
        )
    return model + f"\nD55 0 p3v3_cl MDD_SS34\nD56 n3v3_cl 0 MDD_SS34\n{SS34}\n"


def startup(milliamps: int, weak: bool, capacitance: int = 0) -> Path:
    """Apply a smoothed constant-current load from turn-on or charge a capacitor."""
    model = (BASE / "supply.inc").read_text()
    model = re.sub(r"^Bdraw[46] .*$", "", model, flags=re.MULTILINE)
    src = (BASE / "plugtyp.cir").read_text()
    header = src[: src.index(".include")]
    if weak:
        header = header.replace("19.338", "18.6").replace(
            "rscale=1 efactor=1", "rscale=1.02 efactor=.9"
        )
    deck = [
        header,
        ".param curve_scale=1 bias_a=7m",
        j6_protection(model),
        ".include ../../../lm76003/loss.inc",
    ]
    measures = []
    for rail, a, b in re.findall(r"^I(\w+) (\w+) (\w+) PWL", src, re.MULTILINE):
        deck.append(f"Bload{rail} {a} {b} I={milliamps}m*tanh(V({a},{b})/0.5)")
        measures.append(f".meas tran final_{rail} AVG V({a},{b}) FROM 271m TO 275m")
        if capacitance == 100:
            deck.append(f"Ctest{rail} {a} {b} 100u Rser=20m")
    assert len(measures) == 10
    deck.extend(re.findall(r"^Rreturn.*$", src, re.MULTILINE))
    if capacitance and capacitance != 100:
        deck.append(f"Ctest p12v_out ret12 {capacitance}u Rser=20m")
    deck.extend(
        [
            ".temp 27",
            ".options method=gear threads=1 plotwinsize=0",
            ".tran 0 275m 0 1u uic",
            ".save V(bus) V(jack) V(gin) I(Blim) I(R201) "
            + " ".join(
                "V(" + s + ")"
                for s in sorted(
                    set(
                        re.findall(r"^I\w+ (\w+) \w+ PWL", src, re.MULTILINE)
                        + re.findall(r"^I\w+ \w+ (\w+) PWL", src, re.MULTILINE)
                    )
                )
            ),
            ".meas tran peak12 MAX I(R201) FROM 180m TO 275m",
            ".meas tran peak MAX I(Blim) FROM 180m TO 275m",
            ".meas tran final_bus AVG V(bus) FROM 271m TO 275m",
            ".meas tran final_jack AVG V(jack,gin) FROM 271m TO 275m",
            *measures,
            ".end",
        ]
    )
    if capacitance == 100:
        deck.pop()
        deck.append(".save " + " ".join(f"I(R{i})" for i in range(200, 210)))
        deck.extend(
            f".meas tran peak_r{i} MAX abs(I(R{i})) FROM 180m TO 275m"
            for i in range(200, 210)
        )
        deck.append(".end")
    path = RUNS / f"start_{'weak' if weak else 'nominal'}_{milliamps}.cir"
    if capacitance:
        path = RUNS / f"cap_{capacitance}u.cir"
    path.write_text("\n".join(deck) + "\n", encoding="ascii")
    return path


def reverse() -> Path:
    """Model sustained injection on J6.3 with a source-only bus and a local reservoir."""
    source = make_copy(2, "routed", "base").read_text()
    assert "Rprotection filt local 78m" in source and "Rcontact tap out 50m" in source
    source = source.replace("Rprotection filt local 78m", "Vjoin filt local 0")
    source = source.replace(
        "Rcontact tap out 50m",
        f"Rtrace tap cl 12m\nD55 0 cl MDD_SS34\nRF13 cl fused 78m\nRcontact fused out 47m\n{SS34}",
    )
    source = source.replace("../../../peak_pwm.inc", "../../switching/peak_pwm.inc")
    source = source.replace(
        "Rin src bus 50m",
        "Dsource src bus isolated\n.model isolated D(Ron=50m Roff=1G Vfwd=0)\nCbulk bus 0 200u ic=19 Rser=0.30",
    )
    source = (
        source[: source.index("Iload ")]
        + """Iload out ret PWL(0 25m 3m 25m 3.01m -250m)
.options plotwinsize=0 method=trap threads=1 reltol=0.001 trtol=1 abstol=1n vntol=10u
.temp 27
.tran 0 6m 0 10n uic
.save V(bus) V(out) V(ret) I(Lcoil) I(Rshunt)
.meas tran before AVG V(bus) FROM 2.9m TO 3m
.meas tran after AVG V(bus) FROM 5.9m TO 6m
.meas tran reverse AVG I(Rshunt) FROM 5.9m TO 6m
.end
"""
    )
    path = RUNS / "reverse.cir"
    path.write_text(source, encoding="ascii")
    return path


def run(path: Path) -> dict:
    """Record nonconvergence explicitly and retain the signed reverse current."""
    if sys.argv[1] != "tables":
        subprocess.run(
            [str(Path(sys.argv[1]).resolve(strict=True)), "-b", path.name],
            cwd=RUNS,
            check=False,
            timeout=240,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
    log = path.with_suffix(".log").read_text(encoding="latin1")
    values = {
        n: float(x)
        for n, x in re.findall(r"^(\w+): .*?=([-+.eE\d]+) FROM", log, re.MULTILINE)
    }
    if len(values) != (
        3 if path.stem == "reverse" else 24 if path.stem == "cap_100u" else 14
    ) or re.search("fail|error|warning", log, re.IGNORECASE):
        return {"case": path.stem, "status": "check log"}
    return {"case": path.stem, "status": "complete", **values}


if __name__ == "__main__":
    RUNS.mkdir(exist_ok=True)
    jobs = [
        startup(load, weak) for weak in (False, True) for load in (250, 400, 450, 500)
    ]
    jobs.extend(startup(0, False, c) for c in (1, 10, 47, 100))
    jobs.append(reverse())
    with ThreadPoolExecutor(3) as pool:
        rows = list(pool.map(run, jobs))
    table = HERE / "results.csv"
    with table.open("w", newline="", encoding="ascii") as stream:
        writer = csv.DictWriter(
            stream,
            fieldnames=list(dict.fromkeys(k for row in rows for k in row)),
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {table}")
