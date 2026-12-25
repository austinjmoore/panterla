# Magnetic drive: bench test

Measures how much turning force two rings of magnets pass across a gap before they slip. No motor, electronics or water needed.

![Exploded view seen from below. From the bottom up: test stand, shim, tank ring, lever](exploded.svg)

## What you need

| Part | Pieces | Notes |
| --- | ---: | --- |
| [MagDrive-TestStand.step](print/MagDrive-TestStand.step) | 1 | PETG |
| [MagDrive-TankRing.step](print/MagDrive-TankRing.step) | 1 | PETG |
| [MagDrive-TestLever.step](print/MagDrive-TestLever.step) | 1 | PETG |
| [MagDrive-Shim.step](print/MagDrive-Shim.step) | 4 | PETG, 1 mm each |
| Disc magnet, 8 x 3 mm, N42, magnetised through the thickness | 24 | plus a few spares |
| Epoxy, a clamp, string, a small bag, a kitchen scale | | |

Print every part as the file lies, without supports.

**Magnets:** keep them away from children, pacemakers and other implants. Loose ones jump together and chip or pinch.

## Glue in the magnets

1. Mark one face of every magnet as north: stack them all in one column, then mark the top face of each as you take it off.
2. Glue 12 into the stand and 12 into the ring, with the marks alternating up, down, up, down around the circle.
3. Set each one 0.2 mm below the surface, or at least not above it. Let one harden before you place its neighbour if they pull.

## Measure

1. Clamp the long end of the stand to a table so that the round face stands **vertical**.
2. Slide the ring onto the pin with its magnets towards the stand. It pulls itself in: keep your fingers out of the gap.
3. Push the four pegs of the lever into the ring, with the arm level.
4. Hang the bag from the notch, 100 mm from the centre. Add water or rice slowly until the ring jumps. Weigh the bag.
5. Repeat three times, then add one shim and measure again, up to four shims.

Also try the ring on the four pegs of the real tank, and note whether it goes on and how firmly it sits.

## What to expect

| Shims | Magnet gap | Slips at about | Weight on the arm | Pull when aligned |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4 mm | 54 Ncm | 550 g | 31 N |
| 1 | 5 mm | 40 Ncm | 410 g | 22 N |
| 2 | 6 mm | 30 Ncm | 307 g | 16 N |
| 3 | 7 mm | 23 Ncm | 230 g | 11 N |
| 4 | 8 mm | 17 Ncm | 173 g | 8 N |

These are calculated for ideal magnets ([coupling_force.py](coupling_force.py)). Expect real ones to be somewhat weaker.

**Pass:** at least 200 g with two shims (6 mm). That is about 20 Ncm. A full tank is estimated to need up to about 12 Ncm when it
reverses: about 7 to drag the rollers round, and 5 to turn the tank around in 0.3 seconds.

## How this carries over to the machine

- **The 6 mm gap** is a 2 mm wall, about 2 mm of air, 0.8 mm of plastic over the ring magnets, and about 1 mm between rotor and wall.
- **The pull matters.** 16 N along the shaft may be too much for the motor's bearings, so the rotor needs its own support against
  the wall. The tank is pulled towards the drive as well, so a tyre must stop it on that side.
- **The ring is 22.5 mm deep**, 2.5 mm more than the present star socket. In the author's CAD model that leaves 2.5 mm to the drive box.

To change magnets or sizes, edit the values at the top of [coupling_test.py](coupling_test.py) and run it again.
