"""Estimated slip torque and pull of the magnetic drive at several distances.

Run:  pip install magpylib && python coupling_force.py
Treats the magnets as ideal N42 (1.30 T) with no steel behind them.
"""
import magpylib as magpy
import numpy as np
from scipy.spatial.transform import Rotation

from coupling_test import MAG_D, MAG_H, MAG_R, N

BR = 1.30
MU0 = 4e-7 * np.pi
D, H, R = MAG_D / 1000, MAG_H / 1000, MAG_R / 1000
CENTRES = [(R * np.cos(a), R * np.sin(a), (-1) ** i) for i, a in enumerate(np.arange(N) * 2 * np.pi / N)]


def torque_and_pull(gap, angle, rings=9, steps=16):
    """Force on the driven face: its magnets as charged discs in the field of the driving face."""
    source = magpy.Collection([
        magpy.magnet.Cylinder(polarization=(0, 0, s * BR), dimension=(D, H), position=(x, y, -H / 2))
        for x, y, s in CENTRES])
    points, charge = [], []
    for x, y, s in CENTRES:
        for r in (np.arange(rings) + 0.5) / rings * D / 2:
            for p in np.arange(steps) * 2 * np.pi / steps:
                for z, sign in ((gap, -1), (gap + H, 1)):
                    points.append((x + r * np.cos(p), y + r * np.sin(p), z))
                    charge.append(sign * s * BR / MU0 * 2 * np.pi * r * (D / 2 / rings) / steps)
    points = Rotation.from_euler("z", angle).apply(np.array(points))
    force = np.array(charge)[:, None] * source.getB(points)
    return (points[:, 0] * force[:, 1] - points[:, 1] * force[:, 0]).sum(), force[:, 2].sum()


if __name__ == "__main__":
    print("magnet gap mm | slip torque Ncm | weight at 100 mm, g | pull when aligned N")
    for gap in range(4, 9):
        results = [torque_and_pull(gap / 1000, a) for a in np.linspace(0, 2 * np.pi / N, 13)]
        torque = max(abs(t) for t, _ in results)
        print(f"{gap:13d} | {torque * 100:15.1f} | {torque / 0.1 / 9.81 * 1000:19.0f} | {abs(results[0][1]):.1f}")
