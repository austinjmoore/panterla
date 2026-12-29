"""Checks on test_tank.py: overlaps, magnet gap, liquid level, light paths. Writes section.svg."""
import itertools
import math

import cadquery as cq
import numpy as np

import test_tank as t

parts = t.assembled()
for (a, pa), (b, pb) in itertools.combinations(parts.items(), 2):
    common = pa.intersect(pb)
    vol = sum(s.Volume() for s in common.solids().vals())
    if vol > 0.01 and {a, b} != {"core", "collar"}:  # the collar is meant to grip
        print(f"OVERLAP {a} / {b}: {vol:.1f} mm3")

# Magnet gap: ring recess 0.2, one 1 mm shim, wall, thrust ring, face of the rotor
gap = 0.2 + 1.0 + t.WALL + t.THRUST_H + t.ROTOR_FACE
print(f"Magnet to magnet: {gap:.1f} mm")

# Liquid level, from the solids themselves (reels and film not counted)
inside = t.wp(-t.RECESS).circle(t.PIPE_ID / 2).extrude(t.INSIDE + t.RECESS)
for name in ("drive cap", "hose cap", "core", "collar"):
    inside = inside.cut(parts[name])
R = t.PIPE_ID / 2
need = R - t.FILM_R
print(f"Four reels: {4 * t.REEL_H:.0f} mm in {t.REELS_LEN:.0f} mm; play on the core {t.REEL_BORE - t.CORE_D:.1f} mm; "
      f"{R - t.REEL_D / 2:.1f} mm to the pipe; all film is wet from {need:.0f} mm depth")
for depth in (25, 30, need, 34, 36, 37, 38, 40):
    box = cq.Workplane().box(300, 300, 600).translate((0, -R + depth - 150, 0))
    print(f"depth {depth:.0f} mm: {inside.intersect(box).val().Volume() / 1000:.0f} mL, wets film beyond {R - depth:.0f} mm from the axis")

# Light: random rays through the port in its own plane set must all meet plastic
rng = np.random.default_rng(1)
n = 2_000_000
a = rng.uniform(0, 2 * math.pi, n); r = t.NPT_DRILL / 2 * np.sqrt(rng.uniform(0, 1, n))
x0, y0 = r * np.cos(a), t.PORT_OUT + r * np.sin(a)
a = rng.uniform(0, 2 * math.pi, n); r = t.PORT_D / 2 * np.sqrt(rng.uniform(0, 1, n))
x1, y1 = r * np.cos(a), t.PORT_IN + r * np.sin(a)
open_ = np.ones(n, bool)
lo, hi = t.SLOT
for z in np.linspace(0, t.HOSE_T, 161):
    x, y = x0 + (x1 - x0) * z / t.HOSE_T, y0 + (y1 - y0) * z / t.HOSE_T
    ok = np.zeros(n, bool)
    if z <= hi:
        ok |= np.hypot(x, y - t.PORT_OUT) <= t.NPT_DRILL / 2
    if z >= lo:
        ok |= np.hypot(x, y - t.PORT_IN) <= t.PORT_D / 2
    if lo <= z <= hi:
        ok |= (abs(x) <= t.PORT_D / 2) & (y >= t.PORT_OUT) & (y <= t.PORT_IN)
    open_ &= ok
print(f"Straight rays through a port: {open_.sum()} of {n}")

# Section through the axis, drawn from the solids
def ordered(wire):
    """Edges of a wire end to end, so that corners stay sharp."""
    pts, left = [], [(e.startPoint(), e.endPoint()) for e in wire.Edges()]
    a, b = left.pop(0)
    pts = [a, b]
    while left:
        i, nxt = next((i, q if (p - pts[-1]).Length < 1e-4 else p) for i, (p, q) in enumerate(left)
                      if min((p - pts[-1]).Length, (q - pts[-1]).Length) < 1e-4)
        left.pop(i)
        pts.append(nxt)
    return pts


S, OX, OY = 3.0, 190, 235
COL = {"drive cap": "#e9b872", "hose cap": "#e9b872", "pipe": "#8a8f98", "core": "#6fa8dc", "collar": "#93c47d"}
SHIFT = 4 * t.REEL_H - t.REELS_LEN        # the collar slides up to the last reel
X = lambda z: OX + S * z
Y = lambda y: OY - S * y
out = []
def rect(z0, z1, y0, y1, fill, extra="", stroke="#333"):
    out.append(f'<rect x="{X(z0):.1f}" y="{Y(y1):.1f}" width="{S * (z1 - z0):.1f}" height="{S * (y1 - y0):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="0.8" {extra}/>')
rect(-t.RECESS, t.INSIDE, -R, -R + 37, "#cfe3f7", 'fill-opacity="0.6"', "none")
n_reels, z0 = 4, t.CORE_START + t.ROTOR_T
for i in range(n_reels):
    w = t.REEL_H
    for sgn in (1, -1):
        a, b = sorted((sgn * t.REEL_BORE / 2, sgn * t.REEL_D / 2))
        rect(z0 + i * w + 0.5, z0 + (i + 1) * w - 0.5, a, b, "none", 'stroke-dasharray="5 4"')
plane = cq.Workplane("YZ").rect(400, 1200).extrude(0.01)
for name, part in parts.items():
    for f in part.intersect(plane).faces("<X").vals():
        d = ""
        for w in [f.outerWire(), *f.innerWires()]:
            q = ordered(w)
            dz = SHIFT if name == "collar" else 0
            d += "M" + "L".join(f"{X(v.z + dz):.1f} {Y(v.y):.1f}" for v in q) + "Z"
        out.append(f'<path d="{d}" fill="{COL[name]}" fill-rule="evenodd" stroke="#333" stroke-width="0.8"/>')
cap_out = -t.DRIVE_T
rect(cap_out - 1, cap_out, -6, 6, "#c27ba0")                         # shim
for sgn in (1, -1):
    a, b = sorted((sgn * 3.15, sgn * 32.75))
    rect(cap_out - 23.5, cap_out - 1, a, b, "#d9d2e9")               # hand-turned ring
    for z in (cap_out - 1.2 - t.MAG_H, t.CORE_START + t.ROTOR_FACE):
        rect(z, z + t.MAG_H, sgn * t.MAG_R - 4, sgn * t.MAG_R + 4, "#c0392b")
rect(cap_out - 16, cap_out + 9, -3, 3, "#aaa")                       # dowel
def label(txt, tx, ty, z, y, anchor="middle"):
    out.append(f'<path d="M{tx} {ty + (6 if ty < OY else -16)}L{X(z):.1f} {Y(y):.1f}" stroke="#333" stroke-width="0.8"/>')
    out.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}">{txt}</text>')
label("ring (magnet test)", 80, 60, cap_out - 14, 30)
label("drive cap", 215, 28, -4, 58)
label("pipe", 420, 28, 80, 54)
label("hose cap", 700, 28, t.INSIDE + 8, 58)
label("air vent", 845, 90, t.INSIDE + t.HOSE_T - 2, t.PORT_OUT)
label("hose", 845, 395, t.INSIDE + t.HOSE_T - 2, -t.PORT_OUT)
label("magnets, 6 mm apart", 90, 455, -3, -t.MAG_R)
label("core and magnet disc", 300, 455, 40, -10)
label("reels", 470, 455, 110, -30)
label("TPU collar", 640, 455, t.INSIDE - 11, -17)
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 475" font-family="sans-serif" font-size="14">'
       '<rect width="900" height="475" fill="#fff"/>' + "".join(out) + "</svg>")
(t.HERE / "section.svg").write_text(svg)
