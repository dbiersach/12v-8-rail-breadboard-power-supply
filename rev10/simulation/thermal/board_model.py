#!/usr/bin/env -S uv run python
"""Steady six-layer finite-volume model for the 185 mm by 115 mm REV10 PCB."""

from __future__ import annotations

import io
import itertools
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

import numpy as np
from heat_sources import HERE, ROOT, STAGES, SWITCHES, XY, powers, save_csv
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

WIDTH, HEIGHT = 185, 115
SCALE = 20
COPPER = 390.0
FR4 = 0.30
PLATING = 0.020
HOLES = [(6, 6), (179, 6), (6, 109), (179, 109)]
EXPOSED = {"U4": "31", "U6": "31", "U12": "25"}
PROBES = ["U12", "L5", "L6", "Q2", "F1", "L7"] + STAGES
GERBERS = ROOT / "gerbers"


def copper_images() -> np.ndarray:
    """Rasterize six KiCad sheets at 50 µm in component-side coordinates."""
    layers = []
    file_path = ROOT / "renders/layers.pdf"
    for page in range(1, 7):
        args = [
            "pdftoppm",
            "-r",
            "508",
            "-x",
            "600",
            "-y",
            "360",
            "-W",
            "3700",
            "-H",
            "2300",
            "-singlefile",
            "-f",
            str(page),
            "-l",
            str(page),
            "-png",
            str(file_path),
        ]
        data = subprocess.check_output(args, stderr=subprocess.PIPE)
        assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
        pixels = np.asarray(Image.open(io.BytesIO(data)).convert("RGB"))
        # Reject black drill and edge marks along with white clearances
        mask = np.ptp(pixels, axis=2) > 45
        assert (
            mask.shape == (HEIGHT * SCALE, WIDTH * SCALE) and 0.45 < mask.mean() < 0.995
        )
        layers.append(mask[::-1])
    return np.array(layers)


def pads() -> dict[str, list[tuple]]:
    """Read pad centers, sizes and rotations from KiCad's IPC-D-356 export."""
    file_path = next((ROOT / "verification").glob("*d356.net"))
    result = defaultdict(list)
    for text in file_path.read_text().splitlines():
        match = re.search(
            r"^3[12]7.{17}(\w+)\s+-(\w+).*?X([+-]\d+)Y([+-]\d+)X(\d+)Y(\d+)R(\d+)", text
        )
        if not match:
            continue
        ref, pin, *values = match.groups()
        x, y, w, h = [int(z) * 0.00254 for z in values[:4]]
        h = h or w
        if int(values[4]) % 180 == 90:
            w, h = h, w
        result[ref].append((pin, x, y, w, h, text[3:20].strip()))
    for ref in SWITCHES:
        p = sorted(result[ref])
        assert [r[-1] for r in p] == ["GND_IN", "GND_IN", "ENABLE"] + ["THERM_BIAS"] * 3
        assert np.allclose(np.mean([r[1:3] for r in p], axis=0), XY[ref], atol=0.01)
    return result


def vias() -> list[tuple[float, float, float]]:
    """Read via centers and diameters from the three small tools in the drill file."""
    file_path = next(GERBERS.glob("*-PTH.drl"))
    tools = {}
    result = []
    for text in file_path.read_text().splitlines():
        if match := re.fullmatch(r"(T\d+)C(.*)", text):
            tools[match[1]] = float(match[2])
        elif text in tools:
            diameter = tools[text]
        elif (match := re.fullmatch(r"X([\d.]+)Y-([\d.]+)", text)) and diameter <= 0.30:
            result.append((float(match[1]) - 30, 133 - float(match[2]), diameter))
    assert len(result) == 750
    return result


def stack() -> tuple[np.ndarray, np.ndarray]:
    file_path = next(GERBERS.glob("*.gbrjob"))
    layers = json.loads(file_path.read_text())["MaterialStackup"]
    foil, gaps = [
        np.array([r["Thickness"] for r in layers if r["Type"] == kind]) * 1e-3
        for kind in ("Copper", "Dielectric")
    ]
    assert np.allclose(foil * 1000, [0.07, 0.035, 0.035, 0.035, 0.035, 0.07]) and len(gaps) == 5
    return foil, gaps


def connections(mask: np.ndarray, pitch: float, blended: bool) -> tuple:
    """Assemble sheet, dielectric and barrel conductances in W/K."""
    n = round(pitch * SCALE)
    nx, ny = round(WIDTH / pitch), round(HEIGHT / pitch)
    assert (ny * n, nx * n) == mask.shape[1:]
    dx = pitch / 1000
    foil, gaps = stack()
    depth = np.r_[gaps, 0] / 2 + np.r_[0, gaps] / 2
    index = np.arange(6 * ny * nx, dtype=np.int32).reshape(6, ny, nx)
    y, x = np.mgrid[0:ny, 0:nx] * pitch + pitch / 2
    active = np.ones((ny, nx), bool)
    for hx, hy in HOLES:
        active &= (x - hx) ** 2 + (y - hy) ** 2 > 1.75**2
    ends = []

    def link(a, b, g):
        ends.append(
            (np.asarray(a).ravel(), np.asarray(b).ravel(), np.asarray(g).ravel())
        )

    def lateral(image, cells, valid):
        # Count uninterrupted straight copper strips between cell centers
        h, w = cells.shape[1:]
        if blended:
            fill = image.reshape(6, h, n, w, n).mean(axis=(2, 4))
            coverage = np.minimum(fill[:, :, :-1], fill[:, :, 1:])
        else:
            start = n // 2
            strips = image[:, :, start : start + (w - 1) * n].reshape(6, h, n, w - 1, n)
            coverage = strips.all(axis=4).mean(axis=2)
        g = FR4 * depth[:, None, None] + COPPER * foil[:, None, None] * coverage
        link(cells[:, :, :-1], cells[:, :, 1:], g * (valid[:, :-1] & valid[:, 1:]))

    lateral(mask, index, active)
    lateral(mask.transpose(0, 2, 1), index.transpose(0, 2, 1), active.T)
    link(index[:-1], index[1:], FR4 * dx**2 * active / gaps[:, None, None])
    z = np.r_[0, np.cumsum(gaps + (foil[1:] + foil[:-1]) / 2)]
    for vx, vy, dia in vias():
        # A barrel crosses an isolated plane without making a copper connection
        col, row = int(vx / pitch), int(vy / pitch)
        nodes = [0]
        i, j = round(vy * SCALE), round(vx * SCALE)
        for plane in range(1, 5):
            if mask[plane, i - 5 : i + 5, j - 5 : j + 5].mean() > 0.20:
                nodes.append(plane)
        nodes.append(5)
        for a, b in itertools.pairwise(nodes):
            g = COPPER * np.pi * dia * PLATING * 1e-6 / (z[b] - z[a])
            link(index[a, row, col], index[b, row, col], g)
    left, right, values = [np.concatenate(k) for k in zip(*ends)]
    valid = values > 0
    left, right, values = left[valid], right[valid], values[valid]
    diagonal = np.bincount(
        np.r_[left, right], weights=np.tile(values, 2), minlength=index.size
    )
    return index, active, left, right, values, diagonal


def contact(
    lands: list[tuple], pitch: float, ref: str
) -> tuple[np.ndarray, np.ndarray]:
    """Spread the source in proportion to the pad area inside each mesh square."""
    weights = defaultdict(float)
    for pin, x, y, w, h, _ in lands:
        if pin != EXPOSED.get(ref, pin):
            continue
        for j in range(int((y - h / 2) / pitch), int((y + h / 2) / pitch) + 1):
            for i in range(int((x - w / 2) / pitch), int((x + w / 2) / pitch) + 1):
                area = (min(x + w / 2, (i + 1) * pitch) - max(x - w / 2, i * pitch)) * (
                    min(y + h / 2, (j + 1) * pitch) - max(y - h / 2, j * pitch)
                )
                if (
                    area > 0
                    and 0 <= i < round(WIDTH / pitch)
                    and 0 <= j < round(HEIGHT / pitch)
                ):
                    weights[j * round(WIDTH / pitch) + i] += area
    assert weights, ref
    scale = np.array(list(weights.values()))
    return np.array(list(weights)), scale / scale.sum()


def solve(
    mask: np.ndarray,
    loads: dict,
    pitch: float,
    blended: bool = False,
    bridge: bool = True,
    output_dir: Path = HERE,
    rear_trials: dict[str, tuple[float, list[tuple[float, float]]]] | None = None,
    air_trials: dict[str, tuple[float, float]] | None = None,
    bond_mm: float = 14.0,
) -> tuple:
    """Solve the symmetric heat balance for several independent loading patterns."""
    index, active, left, right, values, diag = connections(mask, pitch, blended)
    lands = pads()
    main = pitch == 0.5 and not blended and bridge
    refs = list(next(iter(loads.values())))
    assert all(set(row) == set(refs) for row in loads.values())
    probe_sites = main and output_dir == HERE and not rear_trials and not air_trials
    sites = {name: contact(lands[name], pitch, name) for name in refs}
    # Eliminate the common package node for the eight SOT-23 regulators
    # The conductance scale represents an assumed parallel bundle of leads
    package = coo_matrix((index.size, index.size)).tocsc()
    if bridge:
        for ref in set(STAGES) - set(EXPOSED):
            nd, w = sites[ref]
            g = (np.diag(w) - np.outer(w, w)) / 23.3
            package += coo_matrix(
                (g.ravel(), (np.repeat(nd, len(nd)), np.tile(nd, len(nd)))),
                shape=package.shape,
            ).tocsc()
    scenarios = [("open", 8, 8)]
    if main:
        scenarios += [("reduced", 5, 6), ("restricted", 3, 4)]
    if rear_trials:
        scenarios = [(name, 8, 8) for name in rear_trials]
    if air_trials:
        if rear_trials:
            assert air_trials.keys() == rear_trials.keys()
        scenarios = [(name, hf, hb) for name, (hf, hb) in air_trials.items()]
    summary = []
    fields = {}
    response = []
    for environment, hf, hb in scenarios:
        sink = np.zeros_like(index, dtype=float)
        sink[0] = hf * active * (pitch / 1000) ** 2
        sink[-1] = hb * active * (pitch / 1000) ** 2
        if rear_trials:
            # Each square bond replaces the air film under its footprint
            resistance, centers = rear_trials[environment]
            assert resistance > 0
            occupied = np.zeros_like(active)
            for x, y in centers:
                i = round((x - bond_mm / 2) / pitch)
                j = round((y - bond_mm / 2) / pitch)
                size = round(bond_mm / pitch)
                area = np.s_[j : j + size, i : i + size]
                assert active[area].size == size**2 and active[area].all()
                assert not occupied[area].any()
                occupied[area] = True
                sink[-1][area] = 1 / (resistance * size**2)
        sink[:, ~active] = 1
        ids = index.ravel()
        matrix = coo_matrix(
            (
                np.r_[-values, -values, diag + sink.ravel()],
                (np.r_[left, right, ids], np.r_[right, left, ids]),
            )
        ).tocsc()
        matrix += package
        factor = splu(matrix, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0)
        for case in list(loads) + (
            PROBES if probe_sites and environment == "open" else []
        ):
            heat = loads.get(case, {case: 0.1})
            source = np.zeros(index.size)
            for ref, power in heat.items():
                nodes, weights = sites[ref]
                source[nodes] += power * weights
            field = factor.solve(source)
            assert np.max(abs(matrix @ field - source)) < 1e-8
            temperatures = {ref: float(field[l] @ w) for ref, (l, w) in sites.items()}
            field = field.reshape(index.shape)
            balance = sink * field
            assert abs(balance.sum() - sum(heat.values())) < 1e-7
            if case in PROBES:
                response.append(
                    dict(
                        source=case,
                        source_K=temperatures[case],
                        U12=temperatures["U12"],
                        **{s: temperatures[s] for s in SWITCHES},
                    )
                )
                continue
            field[:, ~active] = np.nan
            j, i = np.unravel_index(np.nanargmax(field[0]), active.shape)
            x, y = (i + 0.5) * pitch, (j + 0.5) * pitch
            row = dict(
                case=case,
                environment=environment,
                pitch_mm=pitch,
                spreading="area" if blended else ("strips" if bridge else "isolated"),
                front_h=hf,
                back_h=hb,
                source_W=source.sum(),
                front_W=balance[0].sum(),
                back_W=balance[-1].sum(),
                front_mean_K=np.nanmean(field[0]),
                back_mean_K=np.nanmean(field[-1]),
                peak_x=x,
                peak_y=y,
                front_peak_K=np.nanmax(field[0]),
                back_peak_K=np.nanmax(field[-1]),
                U12=temperatures["U12"],
                U5=temperatures["U5"],
                **{s: temperatures[s] for s in SWITCHES},
            )
            row.update(U17=temperatures["U17"], U18=temperatures["U18"])
            if main and environment == "reduced" and case == "plugtyp":
                for name, face in zip(["front", "back"], field[[0, -1]], strict=True):
                    file_path = output_dir / f"reduced_{name}_rise.csv"
                    np.savetxt(file_path, face, fmt="%.5f", delimiter=",")
                    print(f"Saved {file_path}")
            summary.append(row)
            print(
                case,
                environment,
                pitch,
                blended,
                np.round([row["front_peak_K"], row["back_peak_K"]], 3),
                flush=True,
            )
            if main and environment == "open":
                fields[case] = field[[0, -1]]
                save_csv(
                    output_dir / f"{case}_pads.csv",
                    [
                        {
                            "ref": r,
                            "x_mm": XY[r][0],
                            "y_mm": XY[r][1],
                            "rise_K": round(v, 5),
                            "at_30_C": round(v + 30, 3),
                        }
                        for r, v in sorted(temperatures.items(), key=lambda t: -t[1])
                    ],
                )
        del factor
    if probe_sites:
        save_csv(output_dir / "local_response.csv", response)
    return summary, fields


def main() -> None:
    mask = copper_images()
    print("Copper fractions", mask.mean(axis=(1, 2)), flush=True)
    loads = powers()
    summary, fields = solve(mask, loads, 0.5)
    for case, field in fields.items():
        for name, face in zip(["front", "back"], field):
            file_path = HERE / f"{case}_{name}_rise.csv"
            np.savetxt(file_path, face, fmt="%.5f", delimiter=",")
            print(f"Saved {file_path}")
    for pitch, blended, bridge in [
        (1.25, False, True),
        (0.5, True, True),
        (0.5, False, False),
        (1, False, True),
    ]:
        summary += solve(mask, loads, pitch, blended, bridge)[0]
    save_csv(HERE / "balance.csv", summary)


if __name__ == "__main__":
    main()
