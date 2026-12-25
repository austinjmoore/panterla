"""TPU tire for a pool cleaner wheel bearing (Polaris C60 type).

Run:  pip install cadquery && python tire.py
Measure your bearing first and change BEARING_OD and OUTER_WIDTH to match. All dimensions in mm.
"""
from pathlib import Path

import cadquery as cq

BEARING_OD = 28.6      # listed as 1-1/8"
OUTER_WIDTH = 6.4      # outer ring, listed as 1/4"
STRETCH = 0.4          # smaller than the bearing by this much, so that it grips
TREAD = 1.4            # thickness on the bearing
LIP_W, LIP_H = 0.8, 0.5  # small lips on both sides keep the tire on

seat = (BEARING_OD - STRETCH) / 2
outer = seat + TREAD
width = OUTER_WIDTH + 2 * LIP_W
profile = [
    (seat - LIP_H, 0), (outer - 0.4, 0), (outer, 0.4), (outer, width - 0.4), (outer - 0.4, width), (seat - LIP_H, width),
    (seat - LIP_H, width - LIP_W + LIP_H), (seat, width - LIP_W), (seat, LIP_W), (seat - LIP_H, LIP_W - LIP_H),
]
tire = cq.Workplane("XZ").polyline(profile).close().revolve(360, (0, 0, 0), (0, 1, 0))
assert tire.val().isValid() and tire.solids().size() == 1
out = Path(__file__).parent / "print"
out.mkdir(exist_ok=True)
cq.exporters.export(tire, str(out / "Rollers-Tire.step"))
b = tire.val().BoundingBox()
print(f"{b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f} mm, {tire.val().Volume() / 1000:.2f} cm3")
print(f"about {BEARING_OD + 2 * TREAD:.1f} mm across once stretched over the bearing")
