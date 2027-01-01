#!/usr/bin/env -S uv run python
"""Check the pilot, current-return and regulator cases against the archived decks."""

import csv
import re
import sys
import zipfile
from collections import Counter
from itertools import pairwise

import numpy as np

from acceptance import ROOT, TESTS
from load_sweep import LOADS
from routed import CASES, LADDER, TEMPERATURE, read_traces
from socket_panel import DATA, PANEL


def load_table(name: str) -> list[dict[str, str]]:
    """Read a result table relative to the project."""
    with (DATA / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def check_power() -> None:
    """Check the six load decks and temperature assumptions used for the freeze."""
    with zipfile.ZipFile(DATA / "power.zip") as archive:
        assert archive.testzip() is None and len(archive.namelist()) == 2 + 2 * len(
            LOADS
        )
        for case, ma in LOADS.items():
            source = archive.read(case + ".cir").decode()
            assert source.count(f"252m {ma}m)") == 10
            assert ".include supply.inc" in source
        assert b".include loss.inc" in archive.read("supply.inc")
    table = {
        (r["case"], r["array"]): float(r["front_C"]) for r in load_table("thermal.csv")
    }
    assert len(table) == len(LOADS) * 8
    for case, ma in LOADS.items():
        upper = case + "_upper"
        assert table[upper, "bare"] <= TEMPERATURE["bare"]
        assert (
            table[upper, "sixteen30"]
            < table[upper, "sixteen60"]
            < table[upper, "sixteen100"]
            <= TEMPERATURE["sixteen60"]
        )
        if ma <= 100:
            assert table[upper, "sixteen60"] - 3 < 45


def main() -> None:
    """Check connectivity evidence, case coverage, and time to first trip."""
    panel = {(r["deck"], r["rail"]): r for r in load_table("socket_panel.csv")}
    extra = {(r["deck"], r["rail"]): r for r in load_table("acceptance.csv")}
    check_power()
    for file, table in [
        ("cases.zip", "routed.csv"),
        ("socket_panel.zip", "socket_panel.csv"),
        ("acceptance.zip", "acceptance.csv"),
    ]:
        rows = load_table(table)
        with zipfile.ZipFile(DATA / file) as archive:
            assert archive.testzip() is None
            decks = {r["deck"] for r in rows}
            assert decks == set(TESTS if file == "acceptance.zip" else CASES)
            assert len(rows) == 10 * len(decks) and len(archive.namelist()) == 3 * len(
                decks
            )
            for name in decks:
                for leaf in [name + ".cir", name + ".plt", "supply.inc"]:
                    raw = archive.read(name + "/" + leaf)
                    assert b":\\" not in raw
                circuit = archive.read(f"{name}/{name}.cir").decode()
                assert ".include supply.inc" in circuit
                for index, nominal in enumerate(LADDER, 230):
                    match = re.search(rf"(?m)^R{index} \S+ \S+ ([0-9.]+)\s*$", circuit)
                    assert match and abs(float(match[1]) / nominal - 1) <= 0.001001, (
                        name,
                        index,
                    )
                supply = archive.read(name + "/supply.inc").decode()
                assert "4.9920000*V(ramp1)" not in supply
                assert "Rfb1 rawp5 0 83.2k" not in supply
                assert all(
                    f"Swire{j} end{j} contact{j}" in circuit for j in range(2, 12)
                )
                for j in (1, 2):
                    assert f" dmaster{j} sample 0 sampler" in circuit
                    assert f" dslave{j} store 0 sampler" in circuit
                assert circuit.count("Csocket") == (0 if file == "cases.zip" else 10)
        result = {row["deck"]: row for row in rows if row["rail"] == "p3v3"}
        for name in (
            "clock_one",
            "clock_stop",
            "clock_high",
            "clock_never",
            "frozen_one",
        ):
            if name in result:
                assert (
                    not result[name]["qualified_ms"] and not result[name]["run_ms"]
                ), name
        for name in ("clock_running", "frozen_run"):
            if name in result:
                row = result[name]
                assert 400 <= float(row["first_edge_ms"]) < 400.001
                assert 405 <= float(row["qualified_ms"]) < float(row["run_ms"]) < 406
                assert 447 < float(row["last_run_ms"]) < 448
    assert panel["clock_stop", "p3v3"]["request_ms"]
    assert not panel["clock_stop", "p3v3"]["first_edge_ms"]
    assert (
        panel["clock_one", "p3v3"]["first_edge_ms"]
        and extra["frozen_one", "p3v3"]["first_edge_ms"]
    )
    for j in range(2, 12):
        name = "grid_return" if j == 6 else f"open{j}"
        rail = ("p15", "p12", "p9", "p5", "p3v3")[(j - 2) % 5]
        row = panel[name, rail]
        assert 444 < float(row["trip_ms"]) < 449, name
        field = "board_contact_peak_V" if j < 7 else "j7_contact_peak_V"
        assert float(row[field]) > 2.5, (name, field)
    for name in [
        "return_fine",
        "open_idle",
        "open_balanced",
        "negative_only",
        "one_sided",
    ]:
        assert 444 < float(panel[name, "p3v3"]["trip_ms"]) < 449
    for name in [
        "grid25",
        "grid50",
        "grid100",
        "grid500",
        "constant500",
        "no_break",
        "blind_bar",
        "low_ref",
        "high_ref",
        "weak_corner",
    ]:
        assert panel[name, "p3v3"]["run_ms"] and not panel[name, "p3v3"]["trip_ms"], (
            name
        )
    assert not panel["before_start", "p3v3"]["run_ms"]
    for name in ("grid25", "light_cap", "heavy_cap", "grid_leak"):
        row = panel[name, "p15"]
        assert row["run_ms"] and not row["trip_ms"], name
    for name in (
        "leak_heavy",
        "leak_light",
        "leak_fine",
        "leak_fast",
        "limit_start",
        "limit_fast",
    ):
        row = extra[name, "p15"]
        assert row["run_ms"] and not row["trip_ms"], name
    for name in ("over_positive", "limit_negative", "limit_positive"):
        assert 444 < float(extra[name, "p5"]["trip_ms"]) < 445, name
    for name in (
        "screen_low",
        "screen_high",
        "j5_stress",
        "continuous100",
        "continuous250",
    ):
        row = extra[name, "p5"]
        assert row["run_ms"] and not row["trip_ms"], name
        assert 4.75 <= float(row["step_min_V"]) <= float(row["step_max_V"]) <= 5.25, (
            name
        )
        assert not float(row["dump_peak_mA"]), name
    for name in ("continuous100", "continuous250"):
        for (case, rail), row in extra.items():
            if case == name:
                nominal = float(rail[1:].replace("v", "."))
                for bound in ("line_min_V", "line_max_V"):
                    assert abs(abs(float(row[bound])) / nominal - 1) < 0.05, (
                        case,
                        rail,
                        bound,
                    )
    assert 4.75 < float(panel["high_constant", "p5"]["step_min_V"])
    assert all(
        5.025 <= float(row["lower_bound_V"]) <= float(row["upper_bound_V"]) <= 5.115
        for row in load_table("j5_limits.csv")
    )
    assert not panel["broken", "p15"]["run_ms"]
    assert 444 < float(panel["pilot_open", "p3v3"]["trip_ms"]) < 444.01
    assert 444 < float(extra["added_path", "p3v3"]["trip_ms"]) < 449
    assert 445.001 < float(extra["late_break", "p3v3"]["trip_ms"]) < 450.001
    assert float(panel["grid_return", "n3v3"]["event_min_V"]) >= -3.465
    assert float(panel["one_sided", "n3v3"]["event_min_V"]) >= -3.465
    assert float(panel["negative_only", "p3v3"]["event_max_V"]) <= 3.465
    for rail in ["p3v3", "n3v3"]:
        for name in ("constant500", "low_ref", "weak_corner", "high_ref"):
            assert abs(float(panel[name, rail]["error_pct"])) < 5
        assert not float(panel["high_ref", rail]["dump_peak_mA"])
        assert not float(extra["screen_high", rail]["dump_peak_mA"])
        assert float(extra["screen_low", rail]["error_pct"]) < 5
        assert float(extra["return_stress", rail]["error_pct"]) < 5
    limits = load_table("trim_limits.csv")
    assert len(limits) == 124
    assert all(
        3.355 <= float(r["lower_bound_V"]) <= float(r["upper_bound_V"]) <= 3.380
        for r in limits
    )
    for ref in ("R710", "R711"):
        intervals = [r for r in limits if r["site"] == ref]
        assert intervals and all(
            a["measured_max_V"] == b["measured_min_V"] for a, b in pairwise(intervals)
        )
    assert all(
        3.355 <= float(r["trimmed_abs_V"]) <= 3.380 for r in load_table("trim.csv")
    )
    assert len(load_table("mechanical.csv")) == 22
    schedule = load_table("harness.csv")
    assert len(schedule) == 25
    assert {r["Pin"]: r["PCB net"] for r in schedule if r["Header"] == "J7"} == {
        str(j - 6): f"RET{j}" for j in range(7, 12)
    }
    assert len(load_table("return_routes.csv")) == 10
    for j in range(2, 7):
        wires = {
            row["Pin"]: row["PCB net"] for row in schedule if row["Header"] == f"J{j}"
        }
        assert wires["2"] == f"RET{j}" and wires["4"] == f"PILOT{j}"
    parts = {
        ref: part
        for part in load_table("parts.csv")
        for ref in part["References"].split(",")
    }
    placements = {p["Ref"]: p for p in load_table("placement.csv")}
    assert placements.keys() == parts.keys()
    for ref, value, code in [
        ("R112", "10.1k 0.1% SEL", "C4353204"),
        ("R113", "75k 0.1%", "C723587"),
        ("R230", "536 0.1%", "C861466"),
        ("R231", "487 0.1%", "C861427"),
    ]:
        assert parts[ref]["Value"] == value and parts[ref]["Catalog"] == code
    counts = Counter(p["Catalog"] for p in parts.values() if p["Catalog"])
    counts["C286230"] = 16
    assert counts == {r["code"]: int(r["per_board"]) for r in load_table("catalog.csv")}
    for key, part in parts.items():
        assert placements[key]["Val"] == part["Value"]
        assert placements[key]["Package"] == part["Footprint"].split(":")[-1]
    with zipfile.ZipFile(DATA.parent / "HOLD-engineering-only.zip") as archive:
        assert len(archive.namelist()) == 15 and archive.testzip() is None
        for member in archive.namelist():
            assert (
                archive.read(member) == (DATA.parent / "gerbers" / member).read_bytes()
            )
    print(f"Verified all three case sets and {len(placements)} board placements")


def clock_edges() -> None:
    """Count carry edges at each startup and check RUN over the entire saved trace."""
    path = DATA / "clock_edges.csv"
    cases = [
        "grid25",
        "heavy_cap",
        "clock_never",
        "clock_high",
        "clock_stop",
        "clock_one",
        "frozen_one",
        "clock_running",
        "frozen_run",
        "before_start",
    ]
    with path.open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(
            [
                "deck",
                "edges_before_enable_or_timeout",
                "run_pulses",
                "peak_run_V",
                "run_start_ms",
                "run_end_or_window_ms",
                "last_edge_to_off_ms",
            ]
        )
        for name in cases:
            folder = ROOT if name in TESTS else PANEL
            traces = read_traces(folder / name / (name + ".raw"))
            ms = traces["time"] * 1000 + 180
            beat = traces["V(beat)"] - traces["V(gin)"] > 2.5
            edges = np.flatnonzero(beat[1:] & ~beat[:-1]) + 1
            high = traces["V(run)"] > 2.5
            starts = np.flatnonzero(high[1:] & ~high[:-1]) + 1
            ends = np.flatnonzero(~high[1:] & high[:-1]) + 1
            assert not high[0]
            enabled = name in ("grid25", "heavy_cap", "clock_running", "frozen_run")
            stopped = name in ("clock_running", "frozen_run")
            assert len(starts) == int(enabled) and len(ends) == int(stopped), name
            requested = traces["V(request)"] > 2.5
            qualifying = edges[
                (edges < (starts[0] if enabled else len(ms))) & requested[edges]
            ]
            expected = 2 if enabled else int(name in ("clock_one", "frozen_one"))
            assert len(qualifying) == expected, name
            out.writerow(
                [
                    name,
                    len(qualifying),
                    len(starts),
                    round(float(traces["V(run)"].max()), 6),
                    round(float(ms[starts[0]]), 6) if enabled else "",
                    round(float(ms[ends[0] if stopped else -1]), 6) if enabled else "",
                    round(float(ms[ends[0]] - ms[edges[-1]]), 6) if stopped else "",
                ]
            )
    print(f"Saved {path}")


def full_cycle() -> None:
    """Measure J6 over a complete 5 ms scan under steady demand."""
    path = DATA / "scan_cycle.csv"
    with path.open("w", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["deck", "rail", "min_V", "max_V", "peak_to_peak_mV"])
        for name in ["constant500", "no_break", "grid25", "return_copper"]:
            folder = ROOT if name == "return_copper" else PANEL
            traces = read_traces(folder / name / (name + ".raw"))
            ms = traces["time"] * 1000 + 180
            window = (ms >= 442) & (ms < 447)
            for rail in ["p3v3", "n3v3"]:
                v = (traces[f"V(jack_{rail})"] - traces["V(ret3v3)"])[window]
                assert np.all((abs(v) >= 3.135) & (abs(v) <= 3.465))
                out.writerow(
                    [
                        name,
                        rail,
                        round(float(v.min()), 7),
                        round(float(v.max()), 7),
                        round(float(np.ptp(v)) * 1000, 4),
                    ]
                )
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
    if sys.argv[1:] == ["waveforms"]:
        full_cycle()
        clock_edges()
