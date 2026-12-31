#!/usr/bin/env -S uv run python
"""Check LTspice power and solve for both surfaces of the Rev 10 PCB."""

import re
import sys

from run_cases import CASES, HERE, RUNS, THERMAL

sys.path.insert(0, str(THERMAL))
from board_model import copper_images, solve
from heat_sources import SWITCHES, allocate_terms, read_csv, save_csv


def collect(model: str, case: str) -> tuple[dict, dict]:
    """Calculate power crossing the signed sockets and the PCB heat sources."""
    path = RUNS / model / f"{case}.log"
    log = path.read_text(errors="replace")
    if "Total elapsed time" not in log or re.search(
        "fail|warning|error|not found", log, re.IGNORECASE
    ):
        raise ValueError(f"Review {path}")
    values = {
        k: float(v)
        for k, v in re.findall(r"^(\w+): .*?=([-+.eE\d]+)(?=\s|$)", log, re.MULTILINE)
    }
    deck = path.with_suffix(".cir").read_text()
    loads = re.findall(r"^I(\w+) .*?252m ([.\dm]+)\)", deck, re.MULTILINE)
    assert len(loads) == 10
    output = 0.0
    errors = []
    for rail, current in loads:
        amps = float(current.rstrip("m")) * (0.001 if current.endswith("m") else 1)
        sign = 1 if rail.startswith("p") else -1
        nominal = sign * float(rail[1:].replace("v", "."))
        output += sign * values[rail] * amps
        for bound in ("min", "max"):
            errors.append(abs(values[bound + rail] / nominal - 1))
    terms = {k[5:]: v for k, v in values.items() if k.startswith("heat_")}
    assert len(terms) == 145
    terms.update({k: values[k] for k in ("pjack", "ijack", "bias_v")})
    # The deliberately undersized control loses regulation and discharges the bus
    heat = {} if case == "control" else allocate_terms(case, terms, output)
    row = {
        "model": model,
        "case": case,
        "jack_V": values["jackavg"],
        "jack_A": values["ijack"],
        "jack_W": values["pjack"],
        "socket_W": output,
        "board_W": sum(heat.values()) if heat else "",
        "bus_V": values["mean_bus"],
        "min_bus_V": values["busload"],
        "U12_A": values["pathavg"],
        "margin_A": values["limit_a"] - values["pathavg"],
        "max_error_pct": 100 * max(errors),
    }
    for n, rail, coil in [(4, "15", "L3"), (6, "12", "L11")]:
        row[f"U{n}_span_V"] = values["mean_bus"] - values["mean_rawn" + rail]
        row[f"{coil}_A"] = terms[f"winding{n}"]
        row[f"{coil}_W"] = heat.get(coil, "")
        row[f"U{n}_W"] = heat.get(f"U{n}", "")
    return row, heat


def main() -> None:
    """Keep compact results and leave the pad-level exports with the batch files."""
    electrical = []
    loads = {}
    for model, cases in CASES.items():
        for case in cases:
            row, heat = collect(model, case)
            electrical.append(
                {k: round(v, 7) if isinstance(v, float) else v for k, v in row.items()}
            )
            if case != "control":
                loads[f"{model}_{case}"] = heat
    save_csv(HERE / "electrical.csv", electrical)
    summary, _ = solve(copper_images(), loads, 0.5, output_dir=RUNS)
    results = []
    for row in summary:
        name = row["case"]
        model, case = name.split("_", 1)
        pads = {
            p["ref"]: float(p["rise_K"]) for p in read_csv(RUNS / f"{name}_pads.csv")
        }
        result = {
            "model": model,
            "case": case,
            "cooling": row["environment"],
            "board_W": row["source_W"],
            "front_W": row["front_W"],
            "rear_W": row["back_W"],
            "x_mm": row["peak_x"],
            "y_mm": row["peak_y"],
            "front_C": 25 + row["front_peak_K"],
            "rear_C": 25 + row["back_peak_K"],
            "hottest_sensor_pad_C": 25 + max(row[s] for s in SWITCHES),
        }
        # The shared solver exports individual pads only for nominal airflow
        for ref in ("U4", "U6"):
            result[ref + "_pad_C"] = (
                25 + pads[ref] if row["environment"] == "open" else ""
            )
        results.append(
            {
                k: round(float(v), 5) if not isinstance(v, str) else v
                for k, v in result.items()
            }
        )
    save_csv(HERE / "temperatures.csv", results)


if __name__ == "__main__":
    main()
