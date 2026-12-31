#!/usr/bin/env -S uv run python
"""Measure the switching waveform and socket response of each Rev 10 fixture."""

import csv
import re
from pathlib import Path

import numpy as np
from switching_cases import CASES, GAIN_CASES, HERE, RAILS, RUNS


def read_traces(path: Path) -> dict[str, np.ndarray]:
    """Map LTspice double-precision real transient records by trace name."""
    marker = "Binary:\n".encode("utf-16-le")
    with path.open("rb") as stream:
        header, found, _ = stream.read(65536).partition(marker)
    text = header.decode("utf-16-le")
    assert found and "Flags: real double forward nocompression" in text
    names = [line.split()[1] for line in text.split("Variables:\n")[1].splitlines()]
    data = np.memmap(
        path, mode="r", dtype="<f8", offset=len(header) + len(marker)
    ).reshape(-1, len(names))
    assert len(data) == int(text.split("No. Points:")[1].splitlines()[0])
    assert np.isfinite(data).all() and np.all(np.diff(data[:, 0]) >= 0)
    return dict(zip(names, data.T, strict=True))


def average(t: np.ndarray, x: np.ndarray) -> float:
    """Weight adaptive solver samples by the time between them."""
    return float(np.sum(np.diff(t) * (x[1:] + x[:-1]) * 0.5) / (t[-1] - t[0]))


def band(t: np.ndarray, start: float, end: float) -> slice:
    """Select the closed interval of saved solver points."""
    return slice(t.searchsorted(start), t.searchsorted(end, side="right"))


def analyze(u: int, case: str) -> tuple[list[dict], list[dict]]:
    """Check the operating point and report settled and step measurements separately."""
    stem = RUNS / f"u{u}_{case}"
    log = stem.with_suffix(".log").read_text(encoding="latin1")
    assert "Total elapsed time" in log and "highpp:" in log
    assert not re.search(
        "failed|error:|timestep too small|tolerance relaxed", log, re.IGNORECASE
    )
    traces = read_traces(stem.with_suffix(".raw"))
    t = traces["time"]
    label = RAILS[u][0]
    polarity = np.sign(label)
    voltage = traces["V(out)"] - traces["V(ret)"]
    reservoir = polarity * traces["V(g)"]
    ti = u in (4, 6)
    ends = np.array([1, 1.6, 2.2, 2.8] if ti else [3, 6, 9, 12]) * 1e-3
    if u == 4 and case == "full":
        ends = np.array([1.6, 2.2, 2.8, 3.4]) * 1e-3
    assert abs(t[-1] - ends[-1]) < 1e-10
    info = {
        "rail_V": label,
        "ref": f"U{u}",
        "model": "TI" if ti else "proxy",
        "case": case,
    }
    steady = []
    steps = []
    for index, (end, load) in enumerate(zip(ends, [25, 250, 500, 25], strict=True)):
        window = band(t, end - 100e-6, end)
        ts = t[window]
        v = voltage[window]
        raw = reservoir[window]
        current = traces["I(Lcoil)"][window]
        high = traces["V(sw)"][window] > 0.5 * traces["V(bus)"][window]
        edges = ts[1:][high[1:] & ~high[:-1]]
        assert 47 <= len(edges) <= 52 and current.max() > 0 and np.ptp(current) > 0.2
        freq = (len(edges) - 1) / (edges[-1] - edges[0])
        mean = average(ts, v)
        # Average equal phases of the last 40 complete cycles to isolate periodic ripple
        phase = np.arange(256) / 256
        grid = edges[-41:-1, None] + np.diff(edges[-41:])[:, None] * phase
        cycle = np.interp(grid, ts, v).mean(axis=0)
        power = -19 * average(ts, traces["I(Vbus)"][window])
        last = band(t, end - 200e-6, end - 100e-6)
        drift = mean - average(t[last], voltage[last])
        steady.append(
            dict(
                **info,
                load_mA=load,
                plateau=index + 1,
                end_ms=end * 1e3,
                socket_V=mean,
                raw_V=average(ts, raw),
                raw_pp_mV=np.ptp(raw) * 1e3,
                socket_pp_mV=np.ptp(v) * 1e3,
                ac_rms_mV=np.sqrt(average(ts, (v - mean) ** 2)) * 1e3,
                periodic_pp_uV=np.ptp(cycle) * 1e6,
                drift_mV=drift * 1e3,
                freq_kHz=freq / 1e3,
                coil_mean_A=average(ts, current),
                coil_pp_A=np.ptp(current),
                source_W=power,
                load_W=abs(mean) * load / 1000,
            )
        )
        if load == 500:
            for name, value in [("highload", mean), ("highpp", np.ptp(v))]:
                match = re.search(name + r": .*?=([0-9.eE+-]+)", log)
                assert match and abs(value - float(match[1])) < 2e-6, (
                    stem,
                    name,
                    value,
                    match,
                )
        if index == 0:
            continue
        start = ends[index - 1]
        region = band(t, start, end)
        vs = voltage[region]
        prior = steady[-2]["socket_V"]
        extra = max(0, min(mean, prior) - vs.min(), vs.max() - max(mean, prior))
        outside = np.flatnonzero(abs(vs - mean) > 0.005)
        stop = outside[-1] + 1 if len(outside) else 0
        settle = (t[region][stop] - start) * 1e6 if stop < len(vs) else "unsettled"
        steps.append(
            dict(
                **info,
                from_mA=steady[-2]["load_mA"],
                to_mA=load,
                start_ms=start * 1e3,
                delta_signed_mV=(mean - prior) * 1e3,
                min_V=vs.min(),
                max_V=vs.max(),
                peak_from_start_mV=np.max(abs(vs - prior)) * 1e3,
                beyond_endpoints_mV=extra * 1e3,
                settle_5mV_us=settle,
                peak_nominal_error_pct=100 * np.max(abs(vs - label)) / abs(label),
            )
        )
    return steady, steps


def save_table(name: str, rows: list[dict]) -> None:
    """Keep CSV units in the header and use a fixed order for comparisons."""
    path = HERE / name
    with path.open("w", newline="", encoding="ascii") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    k: format(v, ".8g") if isinstance(v, float) else v
                    for k, v in row.items()
                }
            )
    print(f"Saved {path}")


if __name__ == "__main__":
    records = []
    transitions = []
    for case_name in [*CASES, *GAIN_CASES]:
        for number in sorted(RAILS, key=lambda n: -RAILS[n][0]):
            if number in (4, 6) and case_name in GAIN_CASES:
                continue
            levels, edges = analyze(number, case_name)
            records.extend(levels)
            transitions.extend(edges)
    save_table("plateaus.csv", records)
    save_table("transients.csv", transitions)
