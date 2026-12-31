#!/usr/bin/env -S uv run python
"""Allocate saved REV8 LTspice losses to the six-layer REV10 board."""

import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SWITCHES = ["U14", "U15", "U16", "U19"]
CASES = ["plugtyp", "loss"]


def read_csv(file_path: Path) -> list[dict[str, str]]:
    with file_path.open(encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def save_csv(file_path: Path, records: list[dict]) -> None:
    with file_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(f"Saved {file_path}")


PARTS = {r["Ref"]: r for r in read_csv(ROOT / "verification/placement-kicad.csv")}
XY = {k: (float(r["PosX"]), float(r["PosY"])) for k, r in PARTS.items()}
CHANNELS = read_csv(ROOT / "verification/channels.csv")
STAGES = [r["converter"] for r in CHANNELS]
RESULTS = {r["case"]: r for r in read_csv(HERE.parent / "ltspice/results.csv")}


def allocate(case: str) -> dict[str, float]:
    """Split each electrical term once and check the input-to-socket balance."""
    terms = {r["term"]: float(r[case]) for r in read_csv(HERE / "measurements.csv")}
    assert abs(terms["pjack"] - float(RESULTS[case]["pjack"])) < 1e-6
    return allocate_terms(case, terms, float(RESULTS[case]["socket_W"]))


def allocate_terms(
    case: str, readings: dict[str, float], socket_power: float
) -> dict[str, float]:
    """Distribute measured loss terms for a known total output power."""
    terms = readings.copy()
    total = terms.pop("pjack") - socket_power
    terms.pop("ijack")
    terms.pop("bias_v")
    heat = defaultdict(float)

    def share(term: str, refs: list[str], weights: list[float] | None = None) -> None:
        watts = terms.pop(term)
        if weights is None:
            weights = [1.0] * len(refs)
        for ref, weight in zip(refs, weights, strict=True):
            heat[ref] += watts * weight / sum(weights)

    def divider(term: str, first: int, count: int) -> None:
        refs = [f"R{i}" for i in range(first, first + count)]
        values = [PARTS[r]["Val"].split()[0] for r in refs]
        divider_ohms = [
            float(v[:-1]) * (1000 if v.endswith("k") else 1) for v in values
        ]
        share(term, refs, divider_ohms)

    # Two enable resistors followed by the feedback chain for each stage
    groups = [3, 5, 1, 2, 13, 7, 6, 4, 17, 18]
    for row in CHANNELS:
        ref = row["converter"]
        n = int(ref[1:])
        start = 100 + 5 * groups.index(n)
        divider(f"ren{n}", start, 2)
        divider(f"rfb{n}", start + 2, 3 if n in [3, 5, 6, 4, 17, 18] else 2)
        share(f"rbead{n}", [row["bead"]])
        if n not in [3, 1]:
            share(f"rf{n}x", [row["protection"]])
        # The behavioral stage uses mean winding current, with no ripple term
        coil = row["inductor"]
        resistance = 0.030 if coil in ["L1", "L4", "L9", "L10"] else 0.045
        winding_loss = terms.pop(f"winding{n}") ** 2 * resistance
        heat[coil] += winding_loss
        heat[ref] += terms.pop(f"bdraw{n}") - winding_loss
        index = int(row["shunt"][1:]) - 200
        share(f"rw{index}", [row["shunt"], row["socket"].split(".")[0]])
    # The 1.5 W stress sink has no physical footprint
    share("bextra", STAGES)
    for key, ref in {
        "rf1": "F1",
        "l5a": "L5",
        "l5b": "L5",
        "bq2": "Q2",
        "blim": "U12",
        "b35": "U35",
        "bu8": "U8",
        "bu11": "U11",
        "rpath": "FB2",
        "daux": "D17",
    }.items():
        share(key, [ref])
    share("raux", ["R70", "R71"])
    share("raux2", ["R72", "R73"], [2, 1])
    share("baux", SWITCHES)
    share("bpositive", ["U20", "U21", "U22", "U23", "U51"])
    for i, ref in enumerate(["U24", "U25", "U26", "U27", "U52"]):
        share(f"bneg{i}", [ref])
    share("bprotect", [f"U{n}" for n in (28, 29, 30, 31, 32, 33, 34, 36, 39, 50)])
    for term in list(terms):
        share(
            term,
            [
                term.removeprefix("d").upper()
                if term.startswith("dled")
                else term.upper()
            ],
        )
    discrepancy = total - sum(heat.values())
    assert abs(discrepancy) < 0.0005 and set(heat) <= set(PARTS)
    print(case, "unassigned W before balance", discrepancy)
    heat["U12"] += discrepancy
    assert min(heat.values()) >= -1e-8
    return dict(heat)


def powers() -> dict[str, dict[str, float]]:
    """Return the source table and keep board coordinates available for review."""
    loads = {name: allocate(name) for name in CASES}
    refs = sorted(loads["plugtyp"], key=lambda ref: -loads["plugtyp"][ref])
    save_csv(
        HERE / "sources.csv",
        [
            dict(
                ref=ref,
                x_mm=XY[ref][0],
                y_mm=XY[ref][1],
                **{f"{name}_mW": round(p[ref] * 1000, 6) for name, p in loads.items()},
            )
            for ref in refs
        ],
    )
    return loads


if __name__ == "__main__":
    powers()
