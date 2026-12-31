#!/usr/bin/env -S uv run python
"""Compare Rev 10 output paths in independent copies of the switching fixtures."""

import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import measure_switching as measurements
import switching_cases as fixtures

RUNS = HERE / "runs"
fixtures.RUNS = measurements.RUNS = RUNS
measurements.HERE = HERE


@dataclass(frozen=True)
class OutputPath:
    """Series resistances in milliohms and the number of pre-fuse capacitors."""

    fuse: int = 78
    contact: int = 20
    common: int = 35
    shunt: int = 50
    capacitors: int = 1
    trim: bool = False

    def protection(self, u: int) -> int:
        """Keep the electronic fuse resistance on +5 V and +15 V."""
        return {1: 28, 3: 90}.get(u, self.fuse)

    def total(self, u: int) -> int:
        """Include FB2 in the +15 V output path."""
        beads = 50 if u == 3 else 25
        return beads + self.protection(u) + self.contact + self.common + self.shunt


OPTIONS = {
    "routed": OutputPath(contact=50, common=10, capacitors=2, trim=True),
    "routed153": OutputPath(fuse=153, contact=50, common=10, capacitors=2, trim=True),
    "routed_standard": OutputPath(contact=60, common=35, capacitors=2, trim=True),
    "reference_copper": OutputPath(contact=80, common=35),
    "reference153": OutputPath(fuse=153),
    "fitted": OutputPath(),
    "leads": OutputPath(contact=10, common=10),
    "fuse467": OutputPath(fuse=70),
    "sense": OutputPath(shunt=25),
    "filter": OutputPath(capacitors=2),
    "leads_filter": OutputPath(contact=10, common=10, capacitors=2),
    "leads_trim": OutputPath(contact=10, common=10, trim=True),
    "leads_filter_trim": OutputPath(contact=10, common=10, capacitors=2, trim=True),
    "filter_trim": OutputPath(capacitors=2, trim=True),
    "filter_trim153": OutputPath(fuse=153, capacitors=2, trim=True),
    "leads_filter_trim153": OutputPath(
        fuse=153, contact=10, common=10, capacitors=2, trim=True
    ),
}


def make_copy(u: int, name: str, case: str) -> Path:
    """Create a fresh single-rail deck with the stated output-path assumptions."""
    option = OPTIONS[name]
    folder = RUNS / name
    folder.mkdir(exist_ok=True, parents=True)
    fixtures.RUNS = folder
    path = fixtures.build_deck(u, case)
    lines = path.read_text(encoding="ascii").splitlines()
    lines[0] += f" | {name}"
    replacements = {
        "Rprotection": option.protection(u),
        "Rshunt": option.shunt,
        "Rcontact": option.contact,
        "Rreturn": option.common,
    }
    if option.trim:
        if u not in (2, 13):
            raise ValueError("Divider alternatives apply only to J6")
        top = 23200 if u == 2 else 178
        bottom = fixtures.RAILS[u][2]
        nominal = 0.6 * (1 + top / bottom)
    deck = []
    for line in lines:
        key = line.partition(" ")[0]
        if key in replacements:
            line = line.rsplit(" ", 1)[0] + f" {replacements.pop(key)}m"
        if line.startswith(".include "):
            line = line.replace("../", "../../../")
        if option.trim:
            if key == "Rtop":
                line = f"Rtop g fb {top}"
            if key in ("Cbank", "Cfilter", "Cload", "Cloc"):
                charge = (
                    nominal if key == "Cbank" else (nominal if u == 2 else -nominal)
                )
                if key == "Cloc":
                    charge = 19 if u == 2 else 19 + nominal
                line = line.split(" ic=")[0] + f" ic={charge}"
        if key == ".save":
            line += " I(Rprotection) I(Rshunt)"
        deck.append(line)
        if key == "Cfilter" and option.capacitors == 2:
            deck.append(line.replace("Cfilter", "Csecond"))
    assert not replacements
    path.write_text("\n".join(deck) + "\n", encoding="ascii")
    return path


def summarize(u: int, name: str, case: str) -> tuple[dict, list[dict], list[dict]]:
    """Check DC path loss and measure the actual simulated fuse and shunt currents."""
    measurements.RUNS = RUNS / name
    levels, steps = measurements.analyze(u, case)
    data = measurements.read_traces(measurements.RUNS / f"u{u}_{case}.raw")
    option = OPTIONS[name]
    for row in levels + steps:
        row["option"] = name
    t = data["time"]
    first = 0.9e-3 if u in (4, 6) else 2.9e-3
    region = measurements.band(t, first, t[-1])
    shunt = abs(data["I(Rshunt)"][region])
    fuse = abs(data["I(Rprotection)"][region])
    assert 0.4999 < shunt.max() < 0.5001
    swing = abs(levels[0]["socket_V"] - levels[2]["socket_V"]) * 1000
    assert abs(swing - 0.475 * option.total(u)) < 0.6, (name, case, u, swing)
    result = {
        "option": name,
        "case": case,
        "ref": f"U{u}",
        "rail_V": fixtures.RAILS[u][0],
        "path_mohm": option.total(u),
        "drop_mV": swing,
        "socket_25_V": levels[0]["socket_V"],
        "socket_500_V": levels[2]["socket_V"],
        "max_pp_mV": max(r["socket_pp_mV"] for r in levels),
        "max_ac_rms_mV": max(r["ac_rms_mV"] for r in levels),
        "max_periodic_pp_uV": max(r["periodic_pp_uV"] for r in levels),
        "max_step_mV": max(r["peak_from_start_mV"] for r in steps),
        "release_extra_mV": steps[-1]["beyond_endpoints_mV"],
        "max_error_pct": max(r["peak_nominal_error_pct"] for r in steps),
        "max_settle_us": max(r["settle_5mV_us"] for r in steps),
        "peak_fuse_A": fuse.max(),
        "peak_shunt_mV": shunt.max() * option.shunt,
    }
    return result, levels, steps


def study() -> list[tuple[int, str, str]]:
    """Focus on J6 and check the connection assumptions on all outputs."""
    jobs = [
        (u, name, "base")
        for u in (4, 6, 1, 3, 5, 7, 17, 18)
        for name in ("fitted", "leads")
    ]
    for name in OPTIONS:
        cases = ["base", "fine"]
        if name in (
            "fitted",
            "leads",
            "leads_filter",
            "leads_filter_trim",
            "leads_trim",
            "filter_trim",
            "filter_trim153",
            "routed",
            "routed153",
            "routed_standard",
            "leads_filter_trim153",
        ):
            cases.extend(["full", "dcr", "low_gain", "high_gain"])
        jobs.extend((u, name, c) for c in cases for u in (2, 13))
    return jobs


if __name__ == "__main__":
    jobs = study()
    if sys.argv[1] == "tables":
        summary = []
        plateaus = []
        transients = []
        for job in sorted(jobs, key=lambda job: job[0] in (4, 6)):
            result, values, edges = summarize(*job)
            summary.append(result)
            plateaus.extend(values)
            transients.extend(edges)
        measurements.save_table("comparison.csv", summary)
        measurements.save_table("plateaus.csv", plateaus)
        measurements.save_table("transients.csv", transients)
    else:
        if len(sys.argv) > 2:
            jobs = [
                job
                for job in jobs
                if f"u{job[0]}" in sys.argv[2:] or job[1] in sys.argv[2:]
            ]
        if any(u in (4, 6) for u, _, _ in jobs):
            fixtures.prepare_ti()
        paths = [make_copy(*job) for job in jobs]
        print(f"Saved {len(paths)} decks and plots in {RUNS}")
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(fixtures.simulate, paths))
