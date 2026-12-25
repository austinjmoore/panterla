"""Magnetic drive bench test for PanterLA: three printed parts, STEP output.

Run:  pip install cadquery && python coupling_test.py
All dimensions in mm. Change the values below and run again.
"""
from pathlib import Path

import cadquery as cq

OUT = Path(__file__).parent / "print"

# Magnets: 12 per face, N42, alternating poles
N, MAG_R = 12, 26.0            # number, radius of the magnet circle
MAG_D, MAG_H = 8.0, 3.0
POCKET_D = MAG_D + 0.2
RECESS = 0.2                   # magnets sit this far below the surface

# Tank ring: outside, peg positions and peg holes copied from DrumAdapter-StarSocket
RING_D, RING_H = 65.5, 22.5
PEG_R, PEG_W = 27.5, 6.0
PEG_DEPTH = 17.0               # leaves a 5.5 mm face for the magnets
CAVITY_D = 40.0

# Pivot of the test stand: sets the distance between the magnets
PIN_D, SHOULDER_D = 6.0, 12.0
MIN_GAP = 4.0                  # magnet to magnet, with no shim
LEVER = 100.0                  # centre to the notch

STAND_T = 8.0


def magnet_points():
    """Magnets sit between the pegs: the first one is half a step off a peg."""
    return cq.Workplane().polarArray(MAG_R, 180 / N, 360, N)


def ring():
    """Goes on the tank, open side to the tank."""
    r = cq.Workplane().circle(RING_D / 2).extrude(RING_H)
    r = r.cut(cq.Workplane().circle(CAVITY_D / 2).extrude(PEG_DEPTH))
    r = r.cut(cq.Workplane().polarArray(PEG_R, 0, 360, 4).rect(PEG_W, PEG_W).extrude(PEG_DEPTH))
    pockets = magnet_points().circle(POCKET_D / 2).extrude(MAG_H + RECESS)
    r = r.cut(pockets.translate((0, 0, RING_H - MAG_H - RECESS)))
    return r.cut(cq.Workplane().circle((PIN_D + 0.3) / 2).extrude(RING_H))


def stand():
    """Stands in for the motor side. The long end is for a clamp."""
    s = cq.Workplane().rect(76, 76).extrude(STAND_T)
    s = s.union(cq.Workplane().center(-68, 0).rect(70, 50).extrude(STAND_T))
    s = s.cut(magnet_points().circle(POCKET_D / 2).extrude(MAG_H + RECESS)
              .translate((0, 0, STAND_T - MAG_H - RECESS)))
    shoulder = MIN_GAP - 2 * RECESS
    s = s.union(cq.Workplane().circle(SHOULDER_D / 2).extrude(shoulder).translate((0, 0, STAND_T)))
    # reaches 3 mm into the ring with all four shims in place
    return s.union(cq.Workplane().circle(PIN_D / 2).extrude(shoulder + 4 + 3).translate((0, 0, STAND_T)))


def shim():
    return cq.Workplane().circle(SHOULDER_D / 2).circle((PIN_D + 0.3) / 2).extrude(1.0)


def lever():
    """Four pegs like the ones on the tank, and an arm with a notch for a string."""
    a = cq.Workplane().circle(RING_D / 2).extrude(5)
    a = a.union(cq.Workplane().center(55, 0).rect(110, 16).extrude(5))
    a = a.union(cq.Workplane().workplane(offset=5).polarArray(PEG_R, 0, 360, 4)
                .rect(PEG_W - 0.3, PEG_W - 0.3).extrude(12))
    notch = cq.Workplane().polyline([(LEVER - 3, -8), (LEVER + 3, -8), (LEVER, -1)]).close().extrude(5)
    return a.cut(notch).cut(notch.mirror("XZ"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    # every part is exported the way it prints; the ring lies magnet side down
    for name, part in {"TankRing": ring().rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, RING_H)),
                        "TestStand": stand(), "Shim": shim(), "TestLever": lever()}.items():
        solid = part.val()
        assert solid.isValid() and part.solids().size() == 1, name
        b = solid.BoundingBox()
        print(f"{name}: {b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f} mm, {solid.Volume() / 1000:.1f} cm3")
        cq.exporters.export(part, str(OUT / f"MagDrive-{name}.step"))
