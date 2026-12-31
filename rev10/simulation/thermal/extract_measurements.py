#!/usr/bin/env -S uv run python
"""Rebuild the REV10 thermal inputs from adjacent LTspice batch logs."""

import re

from heat_sources import CASES, HERE, RESULTS, save_csv


def readings(case: str) -> dict[str, float]:
    """Read the 145 loss and winding terms and cross-check socket and jack power."""
    file_path = HERE / f"{case}.log"
    data = file_path.read_bytes()
    text = data.decode(
        "utf-16" if data.startswith(b"\xff\xfe") else "utf-8", errors="replace"
    )
    if re.search(r"fail|warning|error|not found", text, re.IGNORECASE):
        raise ValueError(f"Review LTspice messages in {file_path}")
    values = {
        name: float(value)
        for name, value in re.findall(
            r"^(\w+): .*?=([-+.eE\d]+)(?=\s|$)", text, re.MULTILINE
        )
    }
    heat = {name[5:]: v for name, v in values.items() if name.startswith("heat_")}
    socket_power = 0.5 * sum(
        abs(values[sign + rail])
        for sign in ("p", "n")
        for rail in ("15", "12", "9", "5", "3v3")
    )
    assert len(heat) == 145
    assert abs(socket_power - float(RESULTS[case]["socket_W"])) < 1e-5
    assert abs(values["pjack"] - float(RESULTS[case]["pjack"])) < 1e-6
    return dict(
        heat, bias_v=values["bias_v"], pjack=values["pjack"], ijack=values["ijack"]
    )


def main() -> None:
    results = {case: readings(case) for case in CASES}
    terms = results[CASES[0]]
    assert all(result.keys() == terms.keys() for result in results.values())
    rows = []
    for term in terms:
        unit = (
            "A"
            if "winding" in term or term == "ijack"
            else "V"
            if term == "bias_v"
            else "W"
        )
        rows.append(
            dict(term=term, unit=unit, **{case: r[term] for case, r in results.items()})
        )
    save_csv(HERE / "measurements.csv", rows)


if __name__ == "__main__":
    main()
