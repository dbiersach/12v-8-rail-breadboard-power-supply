#!/usr/bin/env -S uv run python
"""Calculate REV9 temperatures with four underside heatsinks on an open board."""

import argparse

import numpy as np
from board_model import copper_images, solve
from heat_sources import HERE, ROOT, allocate, allocate_terms, read_csv, save_csv


def main(reference: bool = False) -> None:
    """Use the archived electrical terms and the underside installation coordinates."""
    output = HERE / "four_heatsinks"
    if not reference:
        output = output / "open_board"
    output.mkdir(parents=True, exist_ok=True)
    contacts = {}
    for site in read_csv(ROOT / "mechanical/heatsink-positions.csv"):
        x, y = float(site["front_X_from_left_mm"]), float(site["Y_from_bottom_mm"])
        assert x + float(site["rear_X_from_left_mm"]) == 185
        assert y + float(site["Y_from_top_mm"]) == 115
        assert int(site["base_mm"]) == 14 and site["side"] == "Bottom"
        assert 7 < x < 178 and 7 < y < 108
        assert all(max(abs(x - a), abs(y - b)) >= 14 for a, b in contacts.values())
        contacts[site["ID"]] = (x, y)
    assert len(contacts) == 4
    loads = {name: allocate(name) for name in ("plugtyp", "loss")}
    for row in read_csv(HERE / "light_load/electrical.csv"):
        name = row["case"]
        terms = {
            r["term"]: float(r[name]) for r in read_csv(HERE / "light_load/terms.csv")
        }
        loads[name] = allocate_terms(name, terms, float(row["socket_W"]))
    rows, fields = solve(
        copper_images(),
        loads,
        0.5,
        cooling_study=True,
        output_dir=output,
        rear_contacts=contacts,
        open_board=not reference,
    )
    save_csv(output / "balance.csv", rows)
    for name, grids in fields.items():
        for side, grid in zip(("front", "back"), grids, strict=True):
            file_path = output / f"{name}_{side}_rise.csv"
            np.savetxt(file_path, grid, delimiter=",", fmt="%.5f")
            print(f"Saved {file_path}")
    for row in rows:
        if row["environment"] == "no_credit":
            baseline = (
                HERE if row["case"] in ("plugtyp", "loss") else HERE / "light_load"
            )
            first = next(
                v
                for v in read_csv(baseline / "balance.csv")
                if v["case"] == row["case"]
                and v["environment"] == ("guard" if reference else "open")
                and v["pitch_mm"] == "0.5"
                and v["spreading"] == "strips"
            )
            for key in ("source_W", "front_peak_K", "back_peak_K"):
                assert abs(float(first[key]) - row[key]) < 1e-6


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reference",
        action="store_true",
        help="Reproduce the 5/6 W/(m² K) placement study",
    )
    main(parser.parse_args().reference)
