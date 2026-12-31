#!/usr/bin/env -S uv run python
"""Screen both J6 trip circuits with the Rev 10 threshold ladder and ramp."""

import csv
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs" / "trip"
SOURCE = HERE.parents[1] / "trip.cir"


def prepare(name: str) -> Path:
    """Change only the two J6 monitors in a copy of the project fault model."""
    deck = SOURCE.read_text(encoding="ascii")
    deck = deck.replace(".step param chan 1 10 1", ".step param chan list 4 5")
    deck = f"* Rev 10 J6 {name} monitor screen\n" + deck[deck.index("\n") + 1 :]
    for n in (4, 5):
        if name == "sense":
            deck = re.sub(
                rf"^(R20{n - 1} .*)\{{shunt\}}", r"\g<1>25m", deck, flags=re.MULTILINE
            )
            deck = re.sub(
                rf"^(Bamp{n} .*)\{{gain\}}", r"\g<1>200", deck, flags=re.MULTILINE
            )
            deck = deck.replace(f"filtered{n} 0 5.305n", f"filtered{n} 0 11.368n")
    deck = deck.replace(
        ".end\n", ".meas tran zero AVG V(vzero) FROM 10u TO 20u\n.end\n"
    )
    path = RUNS / f"{name}.cir"
    path.write_text(deck, encoding="ascii")
    return path


def extract(path: Path) -> list[dict]:
    """Read the actual step order and measurements from LTspice."""
    log = path.with_suffix(".log").read_text(encoding="latin1").lower()
    assert "failed" not in log and "total elapsed time" in log
    steps = re.findall(r"\.step sel=(\d) chan=(\d)", log)
    assert len(steps) == 8
    tables = {}
    for block in log.split("measurement: ")[1:]:
        key = block.splitlines()[0].strip()
        tables[key] = [
            float(x)
            for x in re.findall(r"^\s*\d+\s+([-+0-9.e]+)", block, flags=re.MULTILINE)
        ]
    rows = []
    for index, (selection, channel) in enumerate(steps):
        values = {key: column[index] for key, column in tables.items()}
        assert values["pre"] < 0.1 and values["shut"] < 0.1 and values["held"] < 0.1
        assert values["reset"] > 0.9 and values["retrip"] > 2.5
        assert values["led" + channel] > 1e-3
        assert (
            max(values[f"led{led}"] for led in range(1, 11) if str(led) != channel)
            < 1e-6
        )
        rows.append(
            {
                "option": path.stem,
                "rail_V": 3.3 if channel == "4" else -3.3,
                "range_mA": [25, 50, 100, 500][int(selection) - 1],
                "static_mA": round((values["threshold"] - values["zero"]) * 200, 3),
                "ramp_mA": round(1000 * values["tripa"], 3),
                "enable_off_V": round(values["shut"], 6),
                "reset_fraction": round(values["reset"], 5),
                "second_trip_V": round(values["retrip"], 5),
            }
        )
    return rows


if __name__ == "__main__":
    RUNS.mkdir(exist_ok=True, parents=True)
    results = []
    for option in ("fitted", "sense"):
        source = prepare(option)
        if sys.argv[1] != "tables":
            subprocess.run(
                [str(Path(sys.argv[1]).resolve(strict=True)), "-b", source.name],
                cwd=RUNS,
                check=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
                timeout=120,
            )
        results.extend(extract(source))
    table = HERE / "trip.csv"
    with table.open("w", encoding="ascii", newline="") as stream:
        writer = csv.DictWriter(
            stream, fieldnames=list(results[0]), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(results)
    print(f"Saved {table}")
