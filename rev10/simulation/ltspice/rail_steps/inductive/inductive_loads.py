#!/usr/bin/env -S uv run python
"""Screen loss of a coil lead, reverse current and stalled winding on Rev 10 J6.3."""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
sys.path.insert(0, str(HERE.parent / "protection"))
import startup_faults as fault


def winding(name: str) -> Path:
    """Use the routed U2 stage and keep the converter and remote clamp paths distinct."""
    path = RUNS / name / f"{name}.cir"
    path.parent.mkdir(parents=True, exist_ok=True)
    src = (HERE / "u2_source.inc").read_text()
    src += """
D23 0 g free
.model free D(Ron=40m Roff=10Meg Vfwd=.38)
Lreturn ret 0 50n Rser=10m
Lwire out dut 50n
Cremote dut ret 10u Rser=20m ic=3.3294
"""
    if name.startswith("regen"):
        src += "Iregen dut ret PWL(0 25m 3m 25m 3.01m -250m)\n"
        if name == "regen_load":
            src += "Rother bus 0 190\n"
        src += ".save I(Iregen)\n"
    else:
        cap = 1000 if name == "gap_1nf" else 100
        src += f"""Vgate gate 0 PWL(0 5 3m 5 3.00001m 0)
Scontact dut coil gate 0 contact
.model contact SW(Ron=10m Roff=1G Vt=2.5 Vh=-2.45)
Cgap dut coil {cap}p
Ltest coil ret 100m Rser=33 ic=.1
.save V(coil) I(Ltest)
"""
        if name == "coil_diode":
            src += "Dload ret coil free\n.save I(Dload)\n"
        if name == "socket_diode":
            src += "Dsocket 0 out free\n.save I(Dsocket)\n"
        if name == "coil_cap":
            src = src.replace("Cremote dut", "Cremote coil")
    step = 5 if name.endswith("fine") else 10
    end = 6 if name.startswith("regen") else 5
    src += f""".options plotwinsize=0 method=trap threads=1 numdgt=15 reltol=0.001 trtol=1 abstol=1n vntol=10u
.temp 27
.tran 0 {end}m 0 {step}n uic
.save V(dut) V(ret) V(out) V(bus) I(Rshunt) I(D23)
.end
"""
    path.write_text(src, encoding="ascii")
    return path


def stall() -> Path:
    """Apply a zero-speed winding and leave all overload protection active."""
    name = "stall"
    fault.RUNS = RUNS
    fault.CASES[name] = fault.Trial(setting=500, demand=0, gate_command=True)
    path = fault.prepare(name)
    src = path.read_text().replace(
        ".end\n",
        """Vdrive drive 0 PWL(0 0 254m 0 254.001m 5)
Smotor dut_p3v3 motor drive 0 motor_on
.model motor_on SW(Ron=10m Roff=1G Vt=2.5 Vh=-2.45)
Lmotor motor ret3v3 1m Rser=3
.save I(Lmotor)
.end
""",
    )
    path.write_text(src, encoding="ascii")
    return path


if __name__ == "__main__":
    jobs = [
        winding(name)
        for name in (
            "gap",
            "gap_fine",
            "gap_1nf",
            "socket_diode",
            "coil_diode",
            "coil_cap",
            "regen",
            "regen_load",
        )
    ]
    jobs.append(stall())
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(fault.run, jobs))
