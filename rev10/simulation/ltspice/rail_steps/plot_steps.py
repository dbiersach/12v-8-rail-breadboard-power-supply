#!/usr/bin/env -S uv run python
"""Plot the Rev 10 J6.3 voltage and R203 current at the first load step."""

import io
import os

from rail_steps import HERE, RUNS

os.environ.setdefault("MPLCONFIGDIR", str(RUNS / "matplotlib"))
import matplotlib
import numpy as np
from PIL import Image

from measure_steps import read_traces, write_table

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    """Compare two lead inductances and two values of remote capacitance."""
    fig, axes = plt.subplots(2, 1, figsize=(10, 6.4), sharex=True)
    fig.subplots_adjust(top=0.795, bottom=0.14, left=0.1, right=0.965, hspace=0.23)
    ink = "#172e45"
    fig.text(
        0.10,
        0.932,
        "Rev 10   /   +3.3 V at the load",
        color=ink,
        fontsize=19,
        weight="bold",
    )
    fig.text(
        0.10,
        0.886,
        "LTspice averaged model   •   Five positive loads rise from 25 to 500 mA nominal in 1 µs",
        fontsize=11,
        color=ink,
    )
    peaks = []
    for name, label, color in [
        ("long_dense", "500 nH per lead, 1 µF", "#b74321"),
        ("fast", "100 nH per lead, 1 µF", "#006477"),
        ("bulk", "500 nH per lead, 10 µF", "#735193"),
    ]:
        raw = read_traces(RUNS / name / f"{name}.raw")
        t = (raw["time"] - 0.005) * 1e6
        v = raw["V(dut_p3v3)"] - raw["V(ret3v3)"]
        current = 1000 * raw["I(R203)"]
        region = (t >= -2) & (t <= 35)
        i = np.flatnonzero(region)[np.argmin(v[region])]
        peaks.append(
            {
                "case": name,
                "time_us": t[i],
                "raw_V": raw["V(rawp3v3)"][i],
                "out_V": raw["V(p3v3_out)"][i],
                "lead_drop_V": raw["V(p3v3_out)"][i] - raw["V(dut_p3v3)"][i],
                "return_V": raw["V(ret3v3)"][i],
                "remote_V": v[i],
                "shunt_mA": current[i],
            }
        )
        for ax, y in zip(axes, [v, current], strict=True):
            ax.plot(t[region], y[region], color=color, label=label, linewidth=1.8)
    write_table("j6_minima.csv", peaks)
    axes[0].axhline(3.135, linestyle="--", linewidth=1, color="#932c12")
    axes[0].text(34.7, 3.121, "3.135 V  (−5%)", ha="right", va="top", color="#932c12")
    axes[0].annotate(
        "2.950 V",
        xy=(peaks[0]["time_us"], peaks[0]["remote_V"]),
        xytext=(6, 2.954),
        color=ink,
        arrowprops={"arrowstyle": "->", "color": ink},
    )
    axes[0].set_ylim(2.91, 3.47)
    axes[0].legend(
        loc="lower left",
        bbox_to_anchor=(-0.009, 1.015),
        frameon=False,
        ncol=3,
        borderaxespad=0,
    )
    axes[0].set_ylabel("Load voltage (V)")
    axes[1].set_ylabel("R203 current (mA)")
    axes[1].set_xlabel("Time from the start of the load step (µs)")
    for ax in axes:
        ax.set_xlim(-2, 35)
        ax.grid(color="#dbe4e7", linewidth=0.65)
        ax.set_axisbelow(True)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=6, colors=ink)
    fig.text(
        0.1,
        0.026,
        "J6.3 uses the J6.2 return. The current includes charging the load capacitor. Shutdown is modeled separately.",
        fontsize=9,
        color=ink,
    )
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=160)
    data = buffer.getvalue()
    assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    file_path = HERE / "j6_step.png"
    file_path.write_bytes(data)
    assert file_path.read_bytes() == data
    with Image.open(file_path) as check:
        check.load()
        assert check.format == "PNG"
    print(f"Saved {file_path}")


if __name__ == "__main__":
    main()
