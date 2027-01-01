#!/usr/bin/env -S uv run python
"""Plot Rev 10 simulated startup and remote load voltages from LTspice traces."""

from io import BytesIO

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

from measure_faults import HERE, RUNS, read_traces


def traces(name: str) -> dict:
    """Restore absolute milliseconds after the LTspice save offset."""
    raw = read_traces(RUNS / name / f"{name}.raw")
    raw["ms"] = raw["time"] * 1000 + 180
    return raw


def plot() -> None:
    """Show the sequence of the charging, overcurrent and return faults."""
    ink, blue, orange, green = "#142d46", "#1566aa", "#b13e13", "#006859"
    plt.rcParams.update(
        {
            "font.size": 11,
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": ink,
            "ytick.color": ink,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.edgecolor": "#9ab0c0",
            "axes.titleweight": "bold",
        }
    )
    fig, axes = plt.subplots(3, 1, figsize=(10.5, 10.4))
    fig.subplots_adjust(top=0.88, bottom=0.08, hspace=0.62, left=0.12, right=0.95)
    fig.text(
        0.065,
        0.95,
        "Rev 10   /   Startup and open return at 25 mA",
        fontsize=19,
        weight="bold",
    )
    fig.text(
        0.065,
        0.918,
        "LTspice averaged model    •    50 nH per conductor    •    10 µF per rail    •    27 °C",
    )
    for ax in axes:
        ax.grid(color="#e0e8ef", linewidth=0.7)
        ax.set_axisbelow(True)
    a = axes[0]
    raw = traces("start25_fine")
    x = (raw["ms"] - 209.24) * 1000
    a.plot(
        x, -raw["I(R204)"] * 1000, color=blue, lw=2, label="Forward current, -I(R204)"
    )
    a.axhline(27.03, color=ink, ls="--", label="Static crossing, 27.03 mA")
    a.axvline(
        x[(raw["V(trip)"] >= 2.5).argmax()], color=orange, lw=2, label="Trip request"
    )
    a.set(
        xlim=(-5, 65),
        ylim=(-12, 80),
        ylabel="Current (mA)",
        xlabel="Time from 209.240 ms (µs)",
    )
    a.set_title("Direct connection   /   J6.1 trips during startup", loc="left", pad=10)
    a.legend(frameon=False, loc="upper right")
    a = axes[1]
    raw = traces("charge25")
    for r, c, label in [(207, green, "J2.1, -I(R207)"), (204, blue, "J6.1, -I(R204)")]:
        a.plot(raw["ms"], -1000 * raw[f"I(R{r})"], color=c, lw=1.7, label=label)
    a.axvline(318, color=ink, ls="--")
    a.text(315, 14, "Bypass closes", ha="right")
    a.axvline(331, color=ink, ls="--")
    a.text(329, 7, "Load on", ha="right")
    a.set(
        xlim=(200, 341),
        ylim=(-4, 32),
        ylabel="Current (mA)",
        xlabel="Time from power application (ms)",
    )
    a.set_title(
        "Hypothetical precharge   /   The nominal circuit starts and carries the load",
        loc="left",
        pad=10,
    )
    a.legend(frameon=False, loc="upper center", ncol=2)
    a = axes[2]
    raw = traces("open25_fine")
    for p, c, label in [
        ("p", blue, "J6.3 to remote return"),
        ("n", orange, "J6.1 to remote return"),
    ]:
        v = raw[f"V(dut_{p}3v3)"] - raw["V(ret3v3)"]
        a.plot(raw["ms"] - 334, v, color=c, lw=2.2, label=label)
    a.axvline(0, color=ink, ls="--")
    a.set(
        xlim=(-0.5, 4),
        ylim=(-6.5, 4.5),
        ylabel="Load voltage (V)",
        xlabel="Time from loss of the J6 return (ms)",
    )
    a.set_title(
        "Open return   /   The negative load reaches -5.54 V without a trip",
        loc="left",
        pad=10,
    )
    a.legend(frameon=False, loc="center right")
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    data = buf.getvalue()
    assert data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    path = HERE / "startup_faults.png"
    path.write_bytes(data)
    assert path.read_bytes() == data
    with Image.open(path) as saved:
        assert saved.format == "PNG"
        saved.load()
    print(f"Saved {path}")


if __name__ == "__main__":
    plot()
