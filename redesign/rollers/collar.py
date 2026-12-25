"""Collar that holds a pool cleaner wheel bearing (Polaris C60 type) on the 10 mm rod.

Run:  pip install cadquery && python collar.py
Measure your bearing first and change BEARING_BORE and BEARING_WIDTH to match. All dimensions in mm.
"""
from pathlib import Path

import cadquery as cq

BEARING_BORE = 15.9    # listed as 5/8"
BEARING_WIDTH = 11.1   # inner ring, listed as 7/16"
ROD_BORE = 9.8         # same grip on the 10 mm rod as the original tyre; print in TPU 95A
FLANGE_D, FLANGE_T = 18.5, 1.5

collar = (cq.Workplane().circle(FLANGE_D / 2).extrude(FLANGE_T)
          .faces(">Z").workplane().circle(BEARING_BORE / 2).extrude(BEARING_WIDTH)
          .faces(">Z").chamfer(0.5)
          .faces("<Z").workplane().circle(ROD_BORE / 2).cutThruAll())
assert collar.val().isValid() and collar.solids().size() == 1
out = Path(__file__).parent / "print"
out.mkdir(exist_ok=True)
cq.exporters.export(collar, str(out / "Rollers-BearingCollar.step"))
b = collar.val().BoundingBox()
print(f"{b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f} mm, {collar.val().Volume() / 1000:.2f} cm3")
