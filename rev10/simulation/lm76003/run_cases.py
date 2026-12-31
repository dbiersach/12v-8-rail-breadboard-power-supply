#!/usr/bin/env -S uv run python
"""Run Rev 10 LTspice copies with two LM76003 loss assumptions."""

import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
THERMAL = HERE.parent / "thermal"
ELECTRICAL = HERE.parent / "ltspice"
LIGHT = ("idle", "paired50", "positive50")
PRIMARY = ("plugtyp", "loss", *LIGHT)
LINE = (
    "plugmin",
    "plugmax",
    "full",
    "dip",
    "lowline",
    "stress",
    "upper",
    "pair",
    "positive",
    "negative",
    "reduced",
    "control",
)
CASES = {
    "reference": PRIMARY,
    "curve": PRIMARY,
    "bias": PRIMARY + LINE,
    "half": ("idle", "paired50", "plugtyp"),
}
RUNS = HERE / "runs"


def prepare(model: str, case: str) -> Path:
    """Create a self-contained deck with the same load and source as the control."""
    directory = RUNS / model
    directory.mkdir(parents=True, exist_ok=True)
    folder = THERMAL / "light_load" if case in LIGHT else THERMAL
    if case in LINE:
        folder = ELECTRICAL
    original = (folder / f"{case}.cir").read_text()
    template = (THERMAL / "plugtyp.cir").read_text()
    # Retain the thermal probe definitions for every line and load case
    header = original.split(".options")[0]
    header = re.sub(
        r"^\.include .*supply.inc", ".include supply.inc", header, flags=re.MULTILINE
    )
    deck = header + ".options" + template.split(".options", 1)[1]
    deck = deck.replace("* Rev 8 INA214", f"* Rev 10 {model} INA214")
    measures = "".join(
        f".meas tran mean_{node} AVG V({node}) FROM 274m TO 275m\n"
        for node in ("bus", "rawn12", "rawn15")
    )
    deck = deck.replace("\n.end", "\n" + measures + ".end")
    path = directory / f"{case}.cir"
    path.write_text(deck, encoding="ascii")
    shutil.copyfile(folder / f"{case}.plt", path.with_suffix(".plt"))
    return path


def prepare_model(model: str) -> None:
    """Replace only the input power equations for U4 and U6."""
    directory = RUNS / model
    directory.mkdir(parents=True, exist_ok=True)
    source = (ELECTRICAL / "supply.inc").read_text()
    if model != "reference":
        source, count = re.subn(r"^Bdraw[46] .*?$", "", source, flags=re.MULTILINE)
        assert count == 2
        bias = "7m" if model == "bias" else "0"
        scale = ".5" if model == "half" else "1"
        source += f"\n.param bias_a={bias} curve_scale={scale}\n.include loss.inc\n"
        shutil.copyfile(HERE / "loss.inc", directory / "loss.inc")
    (directory / "supply.inc").write_text(source, encoding="ascii")


def run(path: Path) -> None:
    """Run a batch job and require a fresh, complete measurement log."""
    executable = Path(sys.argv[1]).resolve()
    log = path.with_suffix(".log")
    prior = log.stat().st_mtime_ns if log.exists() else None
    subprocess.run(
        [str(executable), "-b", path.name],
        cwd=path.parent,
        check=True,
        creationflags=subprocess.CREATE_NO_WINDOW,
        timeout=300,
    )
    if log.stat().st_mtime_ns == prior:
        raise RuntimeError(f"Stale log {log}")
    text = log.read_text(errors="replace")
    if "mean_rawn15:" not in text or re.search(
        "fail|warning|error|not found", text, re.IGNORECASE
    ):
        raise RuntimeError(f"Inspect {log}")
    print(f"Saved {log}", flush=True)


if __name__ == "__main__":
    jobs = []
    for model, cases in CASES.items():
        prepare_model(model)
        jobs.extend(prepare(model, case) for case in cases)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(run, jobs))
