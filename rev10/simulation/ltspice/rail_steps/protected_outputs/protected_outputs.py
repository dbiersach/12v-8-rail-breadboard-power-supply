#!/usr/bin/env -S uv run python
"""Generate the Rev 10 protected output concept from the coupled supply decks."""

import re
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
sys.path.insert(0, str(HERE.parent / "protection"))
import startup_faults as source


@dataclass(frozen=True)
class Test:
    ma: int = 25
    bias: int = 0
    event: str = "step"
    cap: float = 10
    step: float = 1
    guard: bool = True
    esr: int = 20
    clamp_error: float = 0
    buffered: bool = False


TESTS = {
    "design25": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "design500": Test(ma=500, esr=10, buffered=True),
    "design_open": Test(esr=10, buffered=True, event="return_open"),
    "design_motor": Test(
        ma=500, esr=10, buffered=True, event="motor_emf", clamp_error=0.005
    ),
    "design_stall": Test(ma=500, esr=10, buffered=True, event="stall"),
    "slow250": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "slow500": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "slow750": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "leak250": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "leak500": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "leak750": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "slew25": Test(esr=10, bias=1, buffered=True, event="loaded"),
    "slew500": Test(ma=500, esr=10, buffered=True),
    "slew_open": Test(esr=10, buffered=True, event="return_open"),
    "slew_motor": Test(
        ma=500, esr=10, buffered=True, event="motor_emf", clamp_error=0.005
    ),
    "slew_stall": Test(ma=500, esr=10, buffered=True, event="stall"),
    "nom25": Test(),
    "esr25": Test(esr=10, bias=1),
    "esr500": Test(ma=500, esr=10),
    "dump_high": Test(ma=500, event="motor_emf", clamp_error=0.01),
    "dump_low": Test(ma=500, event="motor_emf", clamp_error=-0.01),
    "early25": Test(bias=1),
    "late30": Test(bias=-1, event="over_neg"),
    "return25": Test(event="return_open"),
    "return500": Test(ma=500, event="return_open"),
    "stall500": Test(ma=500, event="stall"),
    "nom50": Test(50),
    "nom100": Test(100),
    "nom500": Test(500),
    "early500": Test(500, 1),
    "late25": Test(bias=-1),
    "late600": Test(500, -1, "over_pos"),
    "cap12": Test(cap=12),
    "cap8": Test(cap=8),
    "attached": Test(event="loaded"),
    "open_charge": Test(event="failed"),
    "reverse": Test(ma=500, event="motor_emf", guard=False),
    "reverse_slow": Test(ma=500, event="motor_emf_slow", guard=False),
    "dump": Test(ma=500, event="motor_emf"),
    "dump_slow": Test(ma=500, event="motor_emf_slow"),
    "dump_negative": Test(ma=500, event="motor_emf_negative"),
    "pilot_open": Test(event="pilot_open"),
    "return_loaded": Test(ma=500, event="return_open", step=0.5),
    "reverse_hold": Test(ma=500, event="motor_emf_hold"),
    "return_fine": Test(event="return_open", step=0.5),
}


def prepare(name: str) -> Path:
    """Add the precision front end, precharge, remote pilot and load switches."""
    case = TESTS[name]
    b = case.bias
    source.RUNS = RUNS
    source.CASES[name] = source.Trial(
        setting=case.ma,
        demand=0
        if case.event == "stall" or case.event.startswith("motor_emf")
        else 25
        if case.event.startswith("over")
        else case.ma,
        esr=case.esr,
        uf=case.cap,
        bias=b,
        series=680,
        event=case.event,
        gate_command=True,
        step=case.step,
    )
    path = source.prepare(name)
    inc = path.with_name("supply.inc")
    content = inc.read_text()
    # Include monitor supply loading on the auxiliary regulator and each negative rail
    content = content.replace("sensorIq=65u", f"sensorIq={3.2 if b else 2.5}m")
    content = re.sub(
        r"^R252 .*",
        f"R252 prec div {56 * (1 - 0.001 * b)}k",
        content,
        flags=re.MULTILINE,
    )
    content = re.sub(
        r"^R253 .*",
        f"R253 div gin {10 * (1 + 0.001 * b)}k",
        content,
        flags=re.MULTILINE,
    )
    content = re.sub(
        r"^([BC](?:positive|neg\d)) aux5 ",
        r"\1 sense_supply ",
        content,
        flags=re.MULTILINE,
    )
    content = content.replace("limit(V(aux5,", "limit(V(sense_supply,")
    content += """
* Behavioral linear pass device and precision reference, no internal compensation model
Bpass aux5 sense_supply I=limit((min(V(aux5,gin)-.25,3.6)-V(sense_supply,gin))/.15,0,.08)
Csense sense_supply gin 4.7u Rser=20m
Rdrain sense_supply gin 100k
"""
    content += f"Bprec prec gin V=limit(V(aux5,gin)-.3,0,{3.3 * (1 - 0.002 * b)})\n"
    inc.write_text(content, encoding="ascii")
    deck = path.read_text()
    for i, r in enumerate([510, 510, 1000, 8200, 330, 1000000]):
        sign = -1 if i < ({25: 1, 50: 2, 100: 3, 500: 4}[case.ma]) or i == 5 else 1
        deck = re.sub(
            rf"^(R{230 + i} \S+ \S+) .*",
            rf"\g<1> {r * (1 + 0.001 * b * sign)}",
            deck,
            flags=re.MULTILINE,
        )
    deck = deck.replace("R234 aux5 ", "R234 prec ")
    deck = re.sub(
        r"^\.param ampgain=.*",
        f".param ampgain={100 * (1 + 0.00015 * b)} ampoffset={10 * b}u cmpbias={2.5 * b}m",
        deck,
        flags=re.MULTILINE,
    )
    deck = deck.replace("V(aux5,gin)-.05", "V(sense_supply,gin)-.20")
    deck = deck.replace("5.305n", "5.1n")
    deck = re.sub(
        r"^Bamp(\d+) sense(\d+) gin V=(.*)$",
        r"Bamp\1 wide\2 gin V=\3\nRbw\1 wide\2 sense\2 100\nCbw\1 sense\2 gin 1.45n",
        deck,
        flags=re.MULTILINE,
    )
    # Each return pilot measures the common contact at the remote adapter
    added = [
        ".model path SW(Ron=10m Roff=1G Vt=2.5 Vh=-2.4)",
        ".model fly D(Ron=40m Roff=10Meg Vfwd=.38)",
        ".save V(sense_supply) V(prec) V(armed) V(run) V(bypass) V(pilot)",
    ]
    ready = []
    for rail in source.rails.RAILS:
        pair = rail[1:]
        sign = 1 if rail.startswith("p") else -1
        v = float(pair.replace("v", "."))
        a = f"dut_{rail}"
        out = f"jack_{rail}"
        ret = f"ret{pair}"
        ready.extend(
            [f"({sign}*V({a},{ret})>{0.94 * v})", f"(abs(V({a},cap_{rail}))<.002)"]
        )
        # The disconnect sits after the reservoir so an open return cannot continue to feed the load
        deck = re.sub(
            rf"^B{rail}load .*",
            lambda m, a=a, out=out: m[0].replace(a, out),
            deck,
            flags=re.MULTILINE,
        )
        deck = re.sub(
            r"^Bfault .*",
            lambda m, a=a, out=out: m[0].replace(a, out),
            deck,
            flags=re.MULTILINE,
        )
        anode, cathode = (ret, out) if sign == 1 else (out, ret)
        added.extend(
            [
                f"Sout{rail} {a} {out} run 0 path",
                f"Rout{rail} {out} {ret} 10Meg",
                f"Dfly{rail} {anode} {cathode} fly",
                f"Cport{rail} {out} {ret} 1n Rser=50m",
                f".save V({out}) I(Sout{rail})",
            ]
        )
        if case.buffered:
            # Limit jack voltage slew over 10 ms while retaining a fast shutdown
            assert added[-5].startswith(f"Sout{rail} ")
            added[-5] = (
                f"Bport{rail} {a} {out} I=if(V(run)>2.5,limit(({sign}*min({sign}*V({a},{ret}),{v}*1.06*min(V(rise),1))-V({out},{ret}))/.01,-2,2),0)"
            )
            added[-1] = added[-1].replace("I(Sout", "I(Bport")
            added[-2] = added[-2].replace(" 1n ", " 220n ")
        if name.startswith(("leak", "slow")):
            added.append(
                f"Bleak{rail} {cathode} {anode} I={name[4:]}u*limit(V({cathode},{anode}),0,1)"
            )
    if case.buffered:
        added += [
            "Brise 0 rise I=if(V(run)>2.5,100u,-V(rise)/10)",
            "Crise rise 0 3u"
            if name.startswith(("slow", "design"))
            else "Crise rise 0 1u",
            "Rrise rise 0 1G",
        ]
    deck = re.sub(r"^Vbypass .*", "", deck, flags=re.MULTILINE)
    if case.event == "failed":
        deck = deck.replace(
            "Rcharge0 dut_p15 cap_p15 680", "Rcharge0 dut_p15 cap_p15 1G"
        )
    added += [
        "Bready ready 0 V=if(" + "&".join(ready) + ",5,0)",
        "Rvalid ready valid 1k",
        "Cvalid valid 0 100n",
        "Sarm five armed valid 0 onoff",
        "Carm armed 0 1n",
        "Rarm armed 0 1T",
        "Rbypass armed bypass 1k",
        "Cbypass bypass 0 5n",
        "Rconnect armed connect 1k",
        "Cconnect connect 0 100n",
        "Bpermit permit 0 V=if((V(connect)>3)&(V(trip)<2.5),5,0)",
        "Rrun permit run 1k",
        "Crun run 0 1n",
        "Bpilot pilot 0 V=if("
        + "|".join(f"(abs(V(ret{p}))>.065)" for p in ("15", "12", "9", "5", "3v3"))
        + ",5,0)",
        "Rpilot pilot watch 1k",
        "Cpilot watch 0 2n",
        "Sreturn five trip watch 0 onoff",
        ".save V(watch) V(ready) V(valid)",
    ]
    if case.event == "stall":
        added += [
            "Vdrive drive 0 PWL(0 0 334m 0 334.001m 5)",
            "Smotor jack_p3v3 motor drive 0 path",
            "Lmotor motor ret3v3 1m Rser=3",
            ".save I(Lmotor)",
        ]
    if case.guard:
        # Each polarity has its own local energy path, even when the load switch opens
        for index, rail in enumerate(source.rails.RAILS, 1):
            pair = rail[1:]
            threshold = (
                float(pair.replace("v", "."))
                * (1.03 if case.buffered else 1.034)
                * (1 + case.clamp_error)
            )
            pos, neg = f"jack_{rail}", f"ret{pair}"
            if rail[0] == "n":
                pos, neg = neg, pos
            added.extend(
                [
                    f"Bdump{index} {pos} {neg} I=limit((V({pos},{neg})-{threshold:.5f})/.09,0,1)",
                    f"Brev{index} rev{index} 0 V=if(V(filtered{index},vzero)<-.25,5,0)",
                    f"Rrev{index} rev{index} revreq{index} 1k",
                    f"Crev{index} revreq{index} 0 "
                    + ("20n" if case.event.endswith("slow") else "2n"),
                    f"Srev{index} five trip revreq{index} 0 onoff",
                    f".save I(Bdump{index}) V(revreq{index})",
                ]
            )
        # Pull an interrupted sense lead away from the valid voltage window
        pilot = next(i for i, x in enumerate(added) if x.startswith("Bpilot "))
        added[pilot] = added[pilot].replace("V(ret", "V(pick")
        for p in ("15", "12", "9", "5", "3v3"):
            added.extend([f"Rpull{p} aux5 pick{p} 100k", f"Cpick{p} pick{p} 0 100p"])
            if case.event == "pilot_open" and p == "3v3":
                added.extend(
                    [
                        "Vlead ld 0 PWL(0 5 334m 5 334.001m 0)",
                        "Spilot ret3v3 pick3v3 ld 0 path",
                    ]
                )
            else:
                added.append(f"Rsense{p} ret{p} pick{p} 1")
    if case.event.startswith("motor_emf") and case.guard:
        negative = case.event.endswith("negative")
        pos, neg = ("ret3v3", "jack_n3v3") if negative else ("jack_p3v3", "ret3v3")
        emf = "4.2" if case.event.endswith("hold") else "PWL(0 4.2 335m 4.2 337m 0)"
        added.extend(
            [
                "Vdrive drive 0 PWL(0 0 334m 0 334.001m 5)",
                f"Sdriver {pos} motor drive 0 path",
                "Lmotor motor emf 1m Rser=3",
                f"Vemf emf {neg} {emf}",
                ".save I(Lmotor)",
            ]
        )
    if case.event.startswith("motor_emf") and not case.guard:
        # The voltage source represents back EMF persisting during spin-down
        added.extend(
            [
                "Vdrive drive 0 PWL(0 0 334m 0 334.001m 5)",
                "Sdriver jack_p3v3 motor drive 0 path",
                "Lmotor motor emf 1m Rser=3",
                "Vemf emf ret3v3 PWL(0 4.2 335m 4.2 337m 0)",
                "Brev rev 0 V=if(V(filtered4,vzero)<-.25,5,0)",
                "Rrev rev reverse_request 1k",
                "Crev reverse_request 0 "
                + ("20n" if case.event.endswith("slow") else "2n"),
                "Srev five trip reverse_request 0 onoff",
                "Bdump jack_p3v3 ret3v3 I=limit((V(jack_p3v3,ret3v3)-3.45)/.25,0,1)",
                ".save I(Lmotor) I(Bdump) V(reverse_request)",
            ]
        )
    deck = deck.replace(".end\n", "\n".join(added) + "\n.end\n")
    if name == "slow750":
        # Resolve pass conductance across a finite gate transition at trip
        deck = deck.replace(
            "I=if(V(run)>2.5,limit(", "I=limit((V(run)-2)/1,0,1)*limit("
        ).replace("/.01,-2,2),0)", "/.01,-2,2)")
    path.write_text(deck, encoding="ascii")
    path.with_suffix(".plt").write_bytes((HERE / "protected_outputs.plt").read_bytes())
    return path


if __name__ == "__main__":
    jobs = [prepare(name) for name in (sys.argv[2:] or TESTS)]
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(source.run, jobs))
