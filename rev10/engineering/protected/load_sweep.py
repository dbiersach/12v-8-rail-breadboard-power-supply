#!/usr/bin/env -S uv run python
"""Make six Rev 10 converter power decks for the steady thermal calculation."""

import re
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import trim

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "simulation/lm76003"))
import run_cases

RUNS = HERE / "work/power"
LOADS = {
    "idle": 0,
    "all25": 25,
    "all50": 50,
    "all100": 100,
    "all250": 250,
    "plugtyp": 500,
}


def prepare() -> list[Path]:
    """Keep the same source, feedback and converter loss assumptions across loads."""
    run_cases.RUNS = RUNS
    run_cases.prepare_model("bias")
    template = run_cases.prepare("bias", "plugtyp")
    folder = template.parent
    inc = folder / "supply.inc"
    supply = inc.read_text()
    for index, rail, (target, resistance) in [
        (1, "p5", trim.j5_setting(0.6)[1:]),
        (2, "p3v3", trim.setting("R710", 0.6, 0, 0)[2:]),
        (13, "n3v3", trim.setting("R711", 0.6, 0, 0)[2:]),
    ]:
        supply, count = re.subn(
            rf"(?m)^(Bref{index} .*min\()[0-9.]+",
            lambda m, v=target: m[1] + f"{v:.10f}",
            supply,
        )
        assert count == 1
        ends = f"raw{rail} 0" if rail.startswith("p") else f"0 raw{rail}"
        supply, count = re.subn(
            rf"(?m)^Rfb{index} .*", f"Rfb{index} {ends} {resistance}", supply
        )
        assert count == 1
    inc.write_text(supply, encoding="ascii")
    deck = template.read_text()
    plot = template.with_suffix(".plt").read_bytes()
    jobs = []
    for name, ma in LOADS.items():
        data, count = re.subn(
            r"(?m)^(I\w+ .*252m )\.5\)",
            lambda m, current=ma: m[1] + str(current) + "m)",
            deck,
        )
        assert count == 10
        data = data.replace(
            deck.splitlines()[0],
            f"* Rev 10 converter loss input, {ma} mA on each rail, protection heat allocated separately",
        )
        path = folder / (name + ".cir")
        path.write_text(data, encoding="ascii")
        path.with_suffix(".plt").write_bytes(plot)
        jobs.append(path)
    return jobs


if __name__ == "__main__":
    inputs = prepare()
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(run_cases.run, inputs))
    target = HERE / "verification/power.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in [
            *inputs,
            *(p.with_suffix(".plt") for p in inputs),
            RUNS / "bias/supply.inc",
            RUNS / "bias/loss.inc",
        ]:
            assert b":\\" not in path.read_bytes()
            archive.write(path, path.name)
    print(f"Saved {target}")
