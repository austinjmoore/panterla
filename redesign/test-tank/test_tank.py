"""Bench test tank: reels turn inside a still, light-tight tank. STEP output.

Run:  pip install cadquery && python test_tank.py
All dimensions in mm. Change the values below and run again.
"""
from pathlib import Path

import cadquery as cq

HERE = Path(__file__).parent
OUT = HERE / "print"

# Pipe: 4 inch schedule 40 ABS, cut square
PIPE_OD, PIPE_ID = 114.3, 102.4

# Core that carries the reels. NordicLab's OpenReel Jobo 35/120 has a 25.3 hole, is 90 across and
# 42.5 high when set for 35 mm film (measured in its STEP files), so four are 170 long.
REEL_BORE, REEL_D, REEL_H = 25.3, 90.0, 42.5
FILM_R = 18.25                 # hub of the reel: no film sits closer to the axis than this
CORE_D = 24.5                  # JOBO's own core is about 24.5 (one forum measurement)
REELS_LEN = 176.0              # room for the reels; the collar takes up what is left
COLLAR_LEN = 8.0

# Magnets, as in ../magnetic-drive/coupling_test.py
N, MAG_R, MAG_D, MAG_H = 12, 26.0, 8.0, 3.0
POCKET_D = MAG_D + 0.2
ROTOR_D, ROTOR_FACE, ROTOR_T = 65.5, 0.8, 5.0

# Caps
SIDE, ROD = 124.0, 52.0        # square side; tie rods sit at +-ROD
ROD_D = 4.6                    # clears an 8-32 rod
SKIRT_GAP, SKIRT_T, SKIRT_H = 0.4, 3.0, 15.0
DRIVE_T, WALL = 8.0, 3.0       # drive cap; WALL is what the magnets act through
HOSE_T = 16.0
JOURNAL_D, JOURNAL_L = 14.0, 12.0
JOURNAL_PLAY = 0.4             # on the diameter
THRUST_D, THRUST_H = 20.0, 1.0
DOWEL_D, DOWEL_DEEP = 6.1, 9.0

# Ports: an outer hole and an inner hole, joined by a flat slot, so no straight line leads in
PORT_OUT, PORT_IN = 30.0, 47.6  # distance from the axis
NPT_DRILL, PORT_D = 8.7, 6.0    # 8.7 is the tapping size for 1/8 NPT
SLOT = (7.0, 12.0)              # height of the slot above the outer face

GASKET_T, GASKET_SQUEEZED = 2.0, 1.5
END_PLAY = 1.5

# Distances along the axis, from the inner face of the drive cap (outside its recess)
RECESS = DRIVE_T - WALL
CORE_START = -RECESS + THRUST_H
CORE_LEN = ROTOR_T + REELS_LEN + COLLAR_LEN
INSIDE = CORE_START + CORE_LEN + END_PLAY
PIPE_LEN = INSIDE - 2 * GASKET_SQUEEZED


def wp(z=0.0):
    return cq.Workplane().workplane(offset=z)


def cap(thick):
    """Square plate, outer face at z = 0, with the skirt that covers the pipe."""
    c = wp().rect(SIDE, SIDE).extrude(thick).edges("|Z").fillet(6)
    r = PIPE_OD / 2 + SKIRT_GAP
    c = c.union(wp(thick).circle(r + SKIRT_T).circle(r).extrude(SKIRT_H))
    return c.cut(wp().rect(2 * ROD, 2 * ROD, forConstruction=True).vertices().circle(ROD_D / 2).extrude(thick))


def drive_cap():
    c = cap(DRIVE_T)
    c = c.cut(wp(WALL).circle(ROTOR_D / 2 + 2).extrude(RECESS))
    c = c.union(wp(WALL).circle(THRUST_D / 2).extrude(THRUST_H))
    c = c.union(wp(WALL).circle(JOURNAL_D / 2).extrude(THRUST_H + JOURNAL_L))
    return c.cut(wp().circle(DOWEL_D / 2).extrude(DOWEL_DEEP))


def port(sign):
    """sign -1: hose at the bottom. sign +1: air vent at the top."""
    lo, hi = SLOT
    p = wp().center(0, sign * PORT_OUT).circle(NPT_DRILL / 2).extrude(hi)
    p = p.union(wp(lo).center(0, sign * PORT_IN).circle(PORT_D / 2).extrude(HOSE_T - lo))
    return p.union(wp(lo).center(0, sign * (PORT_OUT + PORT_IN) / 2)
                   .rect(PORT_D, PORT_IN - PORT_OUT).extrude(hi - lo))


def hose_cap():
    c = cap(HOSE_T)
    c = c.union(wp(HOSE_T).circle(JOURNAL_D / 2).extrude(JOURNAL_L))
    return c.cut(port(-1)).cut(port(1))


def core():
    """Magnet disc and reel core in one piece. Magnets go in from above and are covered with epoxy."""
    c = wp().circle(ROTOR_D / 2).extrude(ROTOR_T)
    c = c.union(wp().circle(CORE_D / 2).extrude(CORE_LEN).faces(">Z").edges().chamfer(1))
    c = c.cut(wp(ROTOR_FACE).polarArray(MAG_R, 0, 360, N).circle(POCKET_D / 2).extrude(ROTOR_T))
    return c.cut(wp().circle((JOURNAL_D + JOURNAL_PLAY) / 2).extrude(CORE_LEN))


def collar():
    """TPU, pushed on after the last reel."""
    return wp().circle(20).circle((CORE_D - 0.4) / 2).extrude(COLLAR_LEN)


def gasket():
    return wp().circle(PIPE_OD / 2 + 0.1).circle(PIPE_ID / 2).extrude(GASKET_T)


def gauge():
    """Three steps to try in the hole of a reel."""
    g = wp()
    for i, d in enumerate((25.1, 24.8, 24.5)):
        g = g.union(wp(i * 10).circle(d / 2).extrude(10))
    return g.cut(wp().circle(8).extrude(30))


def pipe():
    return wp(GASKET_SQUEEZED).circle(PIPE_OD / 2).circle(PIPE_ID / 2).extrude(PIPE_LEN)


def assembled():
    """Everything in place; z = 0 is the inner face of the drive cap."""
    return {
        "drive cap": drive_cap().translate((0, 0, -DRIVE_T)),
        "hose cap": hose_cap().mirror("XY").translate((0, 0, INSIDE + HOSE_T)),
        "pipe": pipe(),
        "core": core().translate((0, 0, CORE_START)),
        "collar": collar().translate((0, 0, CORE_START + ROTOR_T + REELS_LEN)),
    }


PARTS = {"DriveCap": drive_cap, "HoseCap": hose_cap, "Core": core,
         "Collar": collar, "Gasket": gasket, "ReelGauge": gauge}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, make in PARTS.items():
        part = make()
        assert part.val().isValid() and part.solids().size() == 1, name
        b = part.val().BoundingBox()
        print(f"{name}: {b.xlen:.1f} x {b.ylen:.1f} x {b.zlen:.1f} mm, {part.val().Volume() / 1000:.0f} cm3")
        cq.exporters.export(part, str(OUT / f"TestTank-{name}.step"))
    print(f"Pipe length: {PIPE_LEN:.1f} mm")
