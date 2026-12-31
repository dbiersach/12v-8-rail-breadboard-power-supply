#!/usr/bin/env -S uv run python
"""Screen REV9 heatsink locations using the six-layer steady-state model."""

import re

import numpy as np
from board_model import (
    EXPOSED,
    GERBERS,
    STAGES,
    connections,
    contact,
    copper_images,
    pads,
)
from heat_sources import HERE, ROOT, allocate, read_csv, save_csv
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import splu

OUT = ROOT / "verification/thermal"
SHAPE = (6, 230, 370)
SIDE = 28
DELTA = 1 / (60 * SIDE**2) - 6 * 0.0005**2
AMBIENT = 25
LABELS = ["U18", "U7", "R123", "U17", "U5", "U2", "U3", "U1", "Input", "U12"]
POINTS = [
    (86.25, 62.75),
    (86.25, 43.25),
    (46.75, 38.25),
    (41.25, 62.75),
    (41.25, 102.25),
    (41.25, 82.75),
    (86.25, 102.25),
    (86.25, 82.75),
    (7.75, 89.25),
    (20.25, 89.25),
]
ROWS = np.array([int(y * 2) for x, y in POINTS])
COLS = np.array([int(x * 2) for x, y in POINTS])
Y, X = np.mgrid[7:108.25:0.5, 7:178.25:0.5].reshape(2, -1)


def board() -> tuple:
    """Assemble the board at reduced airflow without the four rear patches."""
    index, active, left, right, g, diag = connections(copper_images(), 0.5, False)
    assert index.shape == SHAPE
    film = np.zeros(SHAPE)
    film[0] = 5 * active * 0.0005**2
    film[-1] = 6 * active * 0.0005**2
    film[:, ~active] = 1
    ids = index.ravel()
    matrix = coo_matrix(
        (
            np.r_[-g, -g, diag + film.ravel()],
            (np.r_[left, right, ids], np.r_[right, left, ids]),
        )
    ).tocsc()
    source = np.zeros(index.size)
    lands = pads()
    heat = allocate("plugtyp")
    assert min(heat.values()) >= 0
    for ref, watts in heat.items():
        nodes, w = contact(lands[ref], 0.5, ref)
        source[nodes] += watts * w
        if ref in STAGES and ref not in EXPOSED:
            bridge = (np.diag(w) - np.outer(w, w)) / 23.3
            matrix += coo_matrix(
                (
                    bridge.ravel(),
                    (np.repeat(nodes, len(nodes)), np.tile(nodes, len(nodes))),
                ),
                shape=matrix.shape,
            ).tocsc()
    return matrix, film, source


def window_sums(field: np.ndarray) -> np.ndarray:
    """Sum every 14 mm square on the half-millimeter grid."""
    s = np.pad(field, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    return (
        s[SIDE:, SIDE:] - s[:-SIDE, SIDE:] - s[SIDE:, :-SIDE] + s[:-SIDE, :-SIDE]
    ).ravel()


def evaluate(model: tuple, sites: np.ndarray) -> tuple:
    """Solve both faces and find the sensitivity at each selected front cell."""
    matrix, film, source = model
    additions = np.zeros(SHAPE)
    for x, y in zip(X[sites], Y[sites], strict=True):
        i, j = int(2 * x), int(2 * y)
        region = additions[-1, j - 14 : j + 14, i - 14 : i + 14]
        assert region.size == SIDE**2 and not region.any()
        region[:] = DELTA
    system = matrix + diags(additions.ravel(), format="csc")
    factor = splu(system, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0)
    field = factor.solve(source).reshape(SHAPE)
    assert abs(((film + additions) * field).sum() - source.sum()) < 1e-7
    assert np.max(abs(system @ field.ravel() - source)) < 1e-8
    sensitivities = []
    per_cell = []
    for j, i in zip(ROWS, COLS, strict=True):
        probe = np.zeros(SHAPE)
        probe[0, j, i] = 1
        response = factor.solve(probe.ravel()).reshape(SHAPE)
        per_cell.append(DELTA * field[-1] * response[-1])
        sensitivities.append(DELTA * window_sums(field[-1] * response[-1]))
    savings = np.array(sensitivities)
    intercepts = AMBIENT + field[0, ROWS, COLS] + savings[:, sites].sum(axis=1)
    return field, intercepts, savings, np.reshape(per_cell, (len(POINTS), -1))


def bound(offset: np.ndarray, savings: np.ndarray) -> tuple:
    """Maximize a weighted lower bound, allowing all four sinks at any one site."""
    # Add the most effective centers until the lower bound stops rising
    n = len(offset)
    active = set(savings.argmax(axis=1))
    for _ in range(150):
        columns = sorted(active)
        result = linprog(
            np.r_[-offset, 4],
            A_ub=np.c_[savings[:, columns].T, -np.ones(len(columns))],
            b_ub=np.zeros(len(columns)),
            A_eq=[np.r_[np.ones(n), 0]],
            b_eq=[1],
            method="highs",
        )
        assert result.success
        weights = np.maximum(result.x[:-1], 0)
        weights /= weights.sum()
        scores = weights @ savings
        worst = int(scores.argmax())
        lower = float(weights @ offset - 4 * scores[worst])
        if worst in active or abs(lower + result.fun) < 1e-6:
            return lower, weights
        active.add(worst)
    raise RuntimeError("Placement bound failed to converge")


def initial() -> np.ndarray:
    """Read the four centers in component-side coordinates."""
    positions = read_csv(ROOT / "mechanical/heatsink-positions.csv")
    return np.array(
        [
            np.flatnonzero(
                (X == float(r["front_X_from_left_mm"]))
                & (Y == float(r["Y_from_bottom_mm"]))
            ).item()
            for r in positions
        ]
    )


def allowed() -> np.ndarray:
    """Exclude rear ink, mask openings, mounting hardware and board edges."""
    # A square with a half-width of 8 mm includes positioning and rotation error
    valid = (X >= 8) & (X <= 177) & (Y >= 8) & (Y <= 107)

    def avoid(x0: float, y0: float, x1: float, y1: float, margin: float) -> None:
        danger = (
            (X >= x0 - 8 - margin)
            & (X <= x1 + 8 + margin)
            & (Y >= y0 - 8 - margin)
            & (Y <= y1 + 8 + margin)
        )
        valid[danger] = False

    mask = next(GERBERS.glob("*B_Mask.gbr")).read_text()
    ink = next(GERBERS.glob("*B_Silkscreen.gbr")).read_text().split("%LPC*%")[0]
    assert "%ADD10C,0.180000*%" in ink and ink.count("D01*") == 859
    for data in (mask, ink):
        previous = None
        for match in re.finditer(r"X(\d+)Y-(\d+)D0([123])\*", data):
            x = int(match[1]) / 1e6 - 30
            y = 133 - int(match[2]) / 1e6
            if match[3] == "3":
                # All mask apertures fit inside a 4.2 mm square
                radius = 4 if x in (6, 179) and y in (6, 109) else 2.1
                avoid(x, y, x, y, radius)
            elif match[3] == "1":
                assert previous is not None
                px, py = previous
                avoid(min(px, x), min(py, y), max(px, x), max(py, y), 0.09)
            previous = x, y
    assert mask.count("D03*") == 35
    return valid


def local_search(
    cuts: list[tuple], valid: np.ndarray, seed: np.ndarray, radius: float = 185
) -> np.ndarray:
    """Sweep all legal single-sink moves using the accumulated tangent planes."""
    sites = seed.copy()
    for _ in range(24):
        choices = []
        for k in range(4):
            other = np.delete(sites, k)
            good = (
                valid
                & (np.abs(X - X[seed[k]]) <= radius)
                & (np.abs(Y - Y[seed[k]]) <= radius)
            )
            for site in other:
                good &= (np.abs(X - X[site]) >= 16.5) | (np.abs(Y - Y[site]) >= 16.5)
            candidates = np.flatnonzero(good)
            estimates = np.full(candidates.size, -np.inf)
            for intercepts, savings in cuts:
                fixed = intercepts - savings[:, other].sum(axis=1)
                prediction = (fixed[:, None] - savings[:, candidates]).max(axis=0)
                estimates = np.maximum(estimates, prediction)
            pick = estimates.argmin()
            choices.append((estimates[pick], k, candidates[pick]))
        score, k, winner = min(choices)
        if sites[k] == winner:
            break
        sites[k] = winner
    return sites


def propose(cuts: list[tuple], valid: np.ndarray, seed: np.ndarray) -> np.ndarray:
    """Search jointly for four sites, then refine one position at a time."""
    from scipy.optimize import differential_evolution
    from scipy.spatial import cKDTree

    ids = np.flatnonzero(valid)
    tree = cKDTree(np.column_stack((X[ids], Y[ids])))

    def snap(vector: np.ndarray) -> np.ndarray:
        pairs = vector.T.reshape(-1, 4, 2)
        return ids[tree.query(pairs)[1]]

    def objective(vector: np.ndarray) -> np.ndarray:
        layouts = snap(vector)
        fitness = np.full(len(layouts), -np.inf)
        for offset, savings in cuts:
            estimate = (offset[:, None] - savings[:, layouts].sum(axis=2)).max(axis=0)
            fitness = np.maximum(fitness, estimate)
        for a in range(4):
            for b in range(a):
                i, j = layouts[:, a], layouts[:, b]
                overlap = (np.abs(X[i] - X[j]) < 16.5) & (np.abs(Y[i] - Y[j]) < 16.5)
                fitness[overlap] += 20
        return fitness

    result = differential_evolution(
        objective,
        [(8, 177), (8, 107)] * 4,
        seed=123,
        maxiter=160,
        popsize=18,
        polish=False,
        tol=0.00001,
        vectorized=True,
        updating="deferred",
        x0=np.column_stack((X[seed], Y[seed])).ravel(),
    )
    candidate = snap(result.x)[0]
    assert result.fun < 60
    from scipy.optimize import linear_sum_assignment

    cost = np.hypot(X[seed, None] - X[candidate], Y[seed, None] - Y[candidate])
    candidate = candidate[linear_sum_assignment(cost)[1]]
    return local_search(cuts, valid, candidate)


def draw_comparison(first: np.ndarray, best: np.ndarray, records: list[dict]) -> None:
    """Compare the two component-side maps using the same temperature scale."""
    import io

    from PIL import Image, ImageDraw, ImageFont
    from temperature_maps import INK, SLATE, TEAL, colors

    canvas = Image.new("RGB", (2100, 1120), "white")
    draw = ImageDraw.Draw(canvas)

    def label(
        x: int,
        y: int,
        message: str,
        size: int,
        color: str = INK,
        bold: bool = False,
        anchor: str = "lm",
    ) -> None:
        face = "calibrib.ttf" if bold else "calibri.ttf"
        try:
            font = ImageFont.truetype(face, size)
        except OSError:
            font = ImageFont.load_default(size=size)
        draw.text((x, y), message, fill=color, font=font, anchor=anchor)

    label(
        64,
        56,
        "REV9    /    FOUR BONDED HEATSINKS    /    PLACEMENT STUDY",
        30,
        TEAL,
        True,
    )
    label(
        2036,
        56,
        "25 °C ambient     |     19 V at J1     |     500 mA on each of ten outputs",
        30,
        SLATE,
        False,
        "rm",
    )
    draw.line((64, 93, 2036, 93), fill="#b8cbd5", width=2)
    label(64, 154, "How much can moving the heatsinks lower the peak?", 56, INK, True)
    chosen = min(records, key=lambda row: row["peak_C"])
    for x0, grid, row, title in [
        (78, first, records[0], "Current placement"),
        (1097, best, chosen, "Coolest placement tested"),
    ]:
        y0 = 295
        label(x0, 248, title, 40, INK, True)
        label(x0 + 925, 248, f"Peak {row['peak_C']:.2f} °C", 37, TEAL, True, "rm")
        view = Image.fromarray(colors(25 + (grid[::-1] + AMBIENT - 30) * 2.75))
        canvas.paste(view.resize((925, 575), Image.Resampling.BILINEAR), (x0, y0))
        draw.rectangle((x0, y0, x0 + 925, y0 + 575), outline=INK, width=2)
        for x, y in ((6, 6), (179, 6), (6, 109), (179, 109)):
            cx, cy = x0 + x * 5, y0 + 575 - y * 5
            draw.ellipse(
                (cx - 9, cy - 9, cx + 9, cy + 9), fill="white", outline=INK, width=2
            )
        for k in range(1, 5):
            cx = x0 + round(row[f"HS{k}_x_mm"] * 5)
            cy = y0 + 575 - round(row[f"HS{k}_y_mm"] * 5)
            for half, width, color in [(37, 6, INK), (35, 3, "white")]:
                draw.rectangle(
                    (cx - half, cy - half, cx + half, cy + half),
                    outline=color,
                    width=width,
                )
        cx = x0 + round(row["peak_x_mm"] * 5)
        cy = y0 + 575 - round(row["peak_y_mm"] * 5)
        for width, color in [(10, INK), (4, "white")]:
            draw.line((cx - 17, cy, cx + 17, cy), fill=color, width=width)
            draw.line((cx, cy - 17, cx, cy + 17), fill=color, width=width)
        label(x0, 911, "Component side, J1 at left", 28, SLATE)
        label(
            x0 + 925,
            911,
            f"Underside peak {row['rear_C']:.2f} °C",
            28,
            SLATE,
            False,
            "rm",
        )
    ramp = Image.fromarray(colors(np.linspace(25, 80, 920)[None, :]))
    canvas.paste(ramp.resize((920, 25)), (80, 980))
    for tick in range(30, 51, 5):
        x = 80 + (tick - 30) * 46
        label(x, 1035, f"{tick} °C", 26, SLATE, True, "mm")
    label(
        1097,
        987,
        "Squares mark the underside bases. Crosses mark the peaks.",
        30,
        INK,
        True,
    )
    label(
        1097,
        1036,
        "The model assumes 60 K/W per heatsink, including the bond.",
        29,
        SLATE,
    )
    label(
        1097,
        1077,
        "These are PCB surface estimates. Use the bonding drawing for assembly.",
        26,
        SLATE,
    )
    buffer = io.BytesIO()
    canvas.save(buffer, format="PNG")
    data = buffer.getvalue()
    assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    file_path = OUT / "heatsink-placement-study.png"
    file_path.write_bytes(data)
    assert file_path.read_bytes() == data
    with Image.open(file_path) as check:
        check.load()
        assert check.size == canvas.size
    print(f"Saved {file_path}")


def main() -> None:
    """Compare the specified positions and trial placements at the same power."""
    valid = allowed()
    original = initial()
    assert valid[original].all()
    print("Centers on board and after exclusions", len(X), valid.sum(), flush=True)
    model = board()
    records = []
    evidence = []
    cuts = []
    current = original
    best = np.inf
    for step in range(12):
        field, offset, savings, per_cell = evaluate(model, current)
        if step == 0:
            baseline = field[0].copy()
            for side, layer in (("front", 0), ("back", -1)):
                path = HERE / f"four_heatsinks/plugtyp_{side}_rise.csv"
                saved = np.loadtxt(path, delimiter=",")
                assert np.nanmax(np.abs(field[layer] - saved)) < 0.000006
        lower, weights = bound(offset, savings)
        # Relax the squares to any 3,136 distinct rear cells
        count = 4 * SIDE**2
        all_cells = weights @ per_cell
        flexible = weights @ offset - np.partition(all_cells, -count)[-count:].sum()
        cuts.append((offset, savings))
        peak = field[[0, -1]].max() + AMBIENT
        j, i = np.unravel_index(field[0].argmax(), field[0].shape)
        record = dict(
            trial=step,
            peak_C=round(float(peak), 6),
            rear_C=round(float(field[-1].max() + AMBIENT), 6),
            peak_x_mm=i / 2 + 0.25,
            peak_y_mm=j / 2 + 0.25,
            lower_bound_C=round(lower, 6),
            free_shape_bound_C=round(float(flexible), 6),
        )
        for k, site in enumerate(current, 1):
            record[f"HS{k}_x_mm"] = X[site]
            record[f"HS{k}_y_mm"] = Y[site]
        records.append(record)
        print(
            step,
            round(float(peak), 4),
            round(lower, 4),
            list(zip(X[current].tolist(), Y[current].tolist())),
            flush=True,
        )
        for name, (x, y), temp, weight in zip(
            LABELS, POINTS, field[0, ROWS, COLS] + AMBIENT, weights, strict=True
        ):
            evidence.append(
                dict(
                    trial=step,
                    area=name,
                    x_mm=x,
                    y_mm=y,
                    cell_C=round(float(temp), 6),
                    weight=round(float(weight), 12),
                )
            )
        if peak < best:
            best = peak
            winner = current.copy()
            best_grid = field[0].copy()
        assert best >= max(r["lower_bound_C"] for r in records) - 1e-5
        if step == 11:
            break
        current = (
            propose(cuts, valid, winner)
            if step < 8
            else local_search(cuts, valid, winner, 2 ** (10 - step))
        )
        if np.array_equal(current, winner):
            break
    draw_comparison(baseline, best_grid, records)
    save_csv(OUT / "heatsink-trials.csv", records)
    save_csv(OUT / "heatsink-bounds.csv", evidence)


if __name__ == "__main__":
    main()
