#!/usr/bin/env -S uv run python
"""Model signed output leads and the guarded return bar at the load sockets."""

import csv
import re
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import routed

DATA = routed.DATA
BASE = routed.fixture.RUNS
PANEL = BASE.parent / "socket_panel"


def generate(name: str) -> Path:
    """Put cable resistance downstream of the load switch and clamp."""
    folder = PANEL / name
    folder.mkdir(parents=True, exist_ok=True)
    original = BASE / name
    circuit = folder / (name + ".cir")
    deck = (original / (name + ".cir")).read_text()
    supply = (original / "supply.inc").read_text()
    # Rw represents the connection allowance, replaced by each explicit output cable
    supply, count = re.subn(r"(?m)^(Rw[0-9] \S+ \S+) (20|50)m$", r"\1 1u", supply)
    assert count == 10
    for i, rail in enumerate(routed.fixture.source.rails.RAILS, 1):
        pair = rail[1:]
        cap = "1u" if pair in ("3v3", "5") else "220n"
        for element in (
            f"Bport{rail}",
            f"Cport{rail}",
            f"Dfly{rail}",
            f"Bdump{i}",
            f"Blocal{i}",
            "Bcmd",
        ):
            deck = re.sub(
                f"^{element} .*",
                lambda m, rail=rail: m[0].replace("jack_" + rail, "pin_" + rail),
                deck,
                flags=re.MULTILINE,
            )
        deck = deck.replace(
            ".end\n",
            f"Lpanel{rail} pin_{rail} jack_{rail} 50n Rser=20m\n"
            f"Csocket{rail} jack_{rail} ret{pair} {cap} Rser=30m Lser=2n Cpar=1p\n.end\n",
        )
    deck = re.sub(r"(?m)^(Lwire\d+ .*?) Rser=\d+m$", r"\1 Rser=20m", deck)
    assert deck.count("Csocket") == 10
    (folder / "supply.inc").write_text(supply)
    (folder / (name + ".plt")).write_bytes((original / (name + ".plt")).read_bytes())
    circuit.write_text(deck)
    return circuit


def main() -> None:
    """Run panel comparisons and keep the exact inputs with the measurements."""
    names = list(routed.CASES)
    if sys.argv[1] != "tables":
        order = [
            "one_sided",
            "negative_only",
            "grid25",
            "grid_return",
            "no_break",
            "open_balanced",
            "low_ref",
            "constant500",
            "return_fine",
        ]
        order.extend(name for name in names if name not in order)
        with ThreadPoolExecutor(8) as pool:
            list(
                pool.map(
                    routed.fixture.source.run,
                    [generate(n) for n in (sys.argv[2:] or order)],
                )
            )
    routed.fixture.RUNS = PANEL
    rows = [row for n in names for row in routed.measure(n)]
    path = DATA / "socket_panel.csv"
    with path.open("w", newline="") as stream:
        out = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    with zipfile.ZipFile(
        DATA / "socket_panel.zip", "w", zipfile.ZIP_DEFLATED
    ) as archive:
        for name in names:
            for item in (name + ".cir", name + ".plt", "supply.inc"):
                source = PANEL / name / item
                archive.write(source, str(source.relative_to(PANEL)))
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
