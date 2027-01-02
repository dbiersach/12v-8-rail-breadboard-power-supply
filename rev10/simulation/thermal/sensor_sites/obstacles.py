"""Read component and copper bounds with KiCad 10's bundled Python."""

import csv
from pathlib import Path

import pcbnew

HERE = Path(__file__).resolve().parent


def main() -> None:
    """Export placement obstacles in millimeters from the lower left."""
    pcb = next((HERE.parents[2] / "kicad").glob("*.kicad_pcb"))
    board = pcbnew.LoadBoard(str(pcb))
    origin = board.GetDesignSettings().GetAuxOrigin()
    rows = []
    for part in board.GetFootprints():
        if part.GetLayer() != pcbnew.F_Cu:
            continue
        part.BuildCourtyardCaches()
        box = part.GetCourtyard(pcbnew.F_Cu).BBox()
        if box.GetWidth() <= 0 or box.GetHeight() <= 0:
            box = part.GetBoundingBox(False, False)
        rows.append((part.GetReference(), box))
    for track in board.GetTracks():
        if isinstance(track, pcbnew.PCB_VIA):
            rows.append(("via", track.GetBoundingBox()))
        elif track.GetLayer() == pcbnew.F_Cu:
            rows.append(("track", track.GetBoundingBox()))
    path = HERE / "runs/obstacles.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        for ref, box in rows:
            pos = box.GetPosition()
            writer.writerow([
                ref, (pos.x - origin.x) / 1e6, (origin.y - pos.y - box.GetHeight()) / 1e6,
                box.GetWidth() / 1e6, box.GetHeight() / 1e6,
            ])
    print(f"Saved {len(rows)} bounds to {path}")


if __name__ == "__main__":
    main()
