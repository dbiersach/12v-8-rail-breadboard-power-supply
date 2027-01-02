#!/usr/bin/env -S uv run python
"""Plot the Rev 10 temperature field with present and candidate switch centers."""

import io

import matplotlib
import numpy as np
from PIL import Image

from fields import HERE, RUNS, read_csv

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def main() -> None:
    """Show why moving the four switches has little effect on the sensed peak."""
    sites = [r for r in read_csv(HERE/"locations.csv") if r["screen"] == "clear"]
    with np.load(RUNS/"open.npz") as archive:
        face = archive["bias_plugtyp"][0] + 25
    fig = plt.figure(figsize=(11, 6.4), facecolor="white")
    fig.text(.065, .935, "Rev 10    /    How close are the sensors to the hot spots?",
             fontsize=18, weight="bold", color="#183249")
    fig.text(.065, .878, "Ten 500 mA loads    •    25 °C ambient    •    16 underside heatsinks    •    BIAS allowance",
             fontsize=11, color="#385168")
    ax = fig.add_axes([.065,.145,.59,.675])
    im = ax.imshow(face, cmap="inferno", extent=(0,185,0,115), origin="lower", vmin=30, vmax=50)
    ax.set_xlim(0,110)
    ax.set_xlabel("Distance from left edge (mm)")
    ax.set_ylabel("Distance from bottom edge (mm)")
    for row in sites:
        x, y = float(row["fitted_x"]), float(row["fitted_y"])
        a, b = float(row["best_x"]), float(row["best_y"])
        ax.plot([x,a],[y,b],color="white",lw=1,ls=":")
        ax.plot(a,b,marker="s",mfc="#2FE4E4",mec="#14353D",ms=8)
        ax.plot(x,y,marker="o",mfc="none",mec="white",mew=1.4,ms=11)
        ax.text(x+2.6,y+1.9,row["sensor"],fontsize=9,weight="bold",color="white",
                bbox={"fc":"#14253C","ec":"none","alpha":.85,"pad":1.6})
    cb = fig.colorbar(im,cax=fig.add_axes([.592,.18,.013,.59]),ticks=range(30,51,5))
    cb.ax.set_title("°C",fontsize=10)
    fig.legend([Line2D([],[],marker="o",lw=0,mec="#283e55",mfc="none",ms=10),
                Line2D([],[],marker="s",lw=0,mec="#14353D",mfc="#2FE4E4",ms=8)],
               ["Fitted centers","Candidate centers"],loc="upper left",bbox_to_anchor=(.67,.83),
               frameon=False,fontsize=11)
    for dy,label,value in [(0,"Peak PCB surface", np.nanmax(face)),
                           (.095,"Hottest fitted sensor",max(float(r["full_before_C"]) for r in sites)),
                           (.19,"Hottest candidate",max(float(r["full_after_C"]) for r in sites))]:
        fig.text(.685,.62-dy,label,fontsize=11,color="#385168")
        fig.text(.685,.575-dy,f"{value:.1f} °C",fontsize=16,color="#183249",weight="bold")
    fig.text(.685,.18,"The candidates avoid existing front\ntracks and vias. Moving a sensor\nchanges its reading. The hot spot\nremains at U4.",fontsize=10,linespacing=1.45,color="#385168")
    fig.text(.065,.032,"Component-side view, left 110 mm of the board. Estimated steady temperatures on the fitted copper.",
             fontsize=10,color="#385168")
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=145)
    plt.close(fig)
    content = buffer.getvalue()
    assert content.startswith(bytes.fromhex("89504e470d0a1a0a"))
    path = HERE / "sensor_positions.png"
    path.write_bytes(content)
    with Image.open(path) as saved:
        assert saved.format == "PNG" and path.read_bytes() == content
        saved.load()
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
