# Test tank: reels that turn inside a still tank

First bench test for the automatic version. It answers four questions before anything else is designed: do the magnets turn a full set of
reels, does 500 mL wet all the film, does the tank leak, and does it keep light out? No motor, pump or electronics needed. Nothing here has
been printed or tested yet.

![Section through the tank. A ring outside the drive cap turns the core and the reels inside through the wall. Hose at the bottom, air vent at the top](section.svg)

## Reels

The tank is sized for NordicLab's printable **OpenReel Jobo 35/120**, a free download from the [NordicLab shop](https://ko-fi.com/nordiclab/shop).
Its files are not copied here. Measured in the STEP files, set for 35 mm film: 25.3 mm hole, 90 mm across, 42.5 mm high.

- **To print:** four of part A and four of part B, about 240 cm3 (300 g) of PETG in all. NordicLab says they print without supports.
- **Real JOBO 1501 reels** should fit too, because OpenReel is made to work with JOBO tanks, but that is not checked. Try the
  [gauge](print/TestTank-ReelGauge.step) (24.5, 24.8 and 25.1 mm steps) in one first: the 24.5 mm step must slide in. Four together may be
  up to 176 mm long. Otherwise change `CORE_D` and `REELS_LEN` in [test_tank.py](test_tank.py) and run it again.

## What you need

| Part | Pieces | Notes |
| --- | ---: | --- |
| [TestTank-DriveCap.step](print/TestTank-DriveCap.step) | 1 | Black PETG |
| [TestTank-HoseCap.step](print/TestTank-HoseCap.step) | 1 | Black PETG |
| [TestTank-Core.step](print/TestTank-Core.step) | 1 | Black PETG, 189 mm tall |
| [TestTank-Collar.step](print/TestTank-Collar.step) | 1 | TPU 95A |
| [TestTank-Gasket.step](print/TestTank-Gasket.step) | 2 | TPU 95A |
| MagDrive-TankRing, MagDrive-TestLever, MagDrive-Shim | 1 each | From the [magnetic drive test](../magnetic-drive/README.md), with its 12 magnets |
| Disc magnet, 8 x 3 mm, N42 | 12 | In addition to the 24 for the magnetic drive test |
| Black ABS drain pipe, 4 inch, schedule 40 | 183.5 mm | 4.5 in outside, about 4.03 in inside; solid wall if you can get it |
| Steel dowel pin, 6 x 25 mm | 1 | |
| Threaded rod, 8-32, about 9.5 in, with 2 washers and 2 nuts each | 4 | Wing nuts at one end make it easier to open |
| Nylon hose fitting, 1/8 NPT to 1/4 in barb | 2 | |
| Black hose for the fittings | about 2 ft | Clear hose would let light in |
| Slow epoxy, PTFE tape | | |

Print every part as the file lies, without supports. Use at least 5 walls and 40% infill for the caps, so that they do not seep.

## Put it together

1. **Pipe:** cut it square and smooth both ends. If the cut shows foam inside the wall, seal the ends with ABS cement.
2. **Core:** glue 12 magnets into the disc, alternating north and south, and fill the pockets level with epoxy. Bare magnets rust in chemistry.
3. **Drive cap:** glue the dowel into the hole in the outer face. It must not go through.
4. **Hose cap:** cut the threads with a 1/8 NPT tap, or ease the fittings in with PTFE tape. Stop when they feel firm.
5. Slide the reels on the core and push the collar firmly against the last one. Its grip is what makes the reels turn with the core.
6. Lay a gasket in each cap. Join drive cap, core, pipe and hose cap, with one port straight **down** and the other straight up.
7. Fit the four rods and tighten the nuts evenly, a little at a time, until the gaskets are just squeezed.
8. Outside, put one shim and then the magnet ring on the dowel, magnets towards the tank, and the lever on the ring.

Put the tank at the edge of a table, so that the lever can swing past it. Raise the drive end by about 3 mm, so that it drains to the hose.

## Test

| # | Test | Pass |
| ---: | --- | --- |
| 1 | **Dry turn.** Turn the lever slowly, then quickly, and reverse it | All reels follow, with no slip and no rubbing |
| 2 | **Leak.** Fill with 500 mL through the lower hose and leave it for 30 minutes, then turn the reels for 5 minutes | No drip |
| 3 | **Wetting.** Load four rolls of scrap film. Fill with 500 mL, turn for 30 seconds, drain and open | The film is wet along its whole length, on every reel |
| 4 | **Draining.** Collect what runs out in 60 seconds and weigh it (1 g is 1 mL) | At least 485 of the 500 mL |
| 5 | **Turning force.** With 500 mL in, hang a bag from the lever's notch and add weight until the reels turn | 100 g or less |
| 6 | **Light.** In the dark, load a scrap of ISO 400 film. Leave the tank in daylight for 10 minutes, turning it, then develop the scrap in your usual tank next to one that stayed in the dark | The two look the same |

Keep the outer end of the hose uncovered in test 6, because the bends inside the cap should do the work.

Test 5 leaves room: the magnets are calculated to slip at about 300 g at this distance.

## What was checked in the model

Run [check_tank.py](check_tank.py) to repeat these.

- The parts do not overlap, apart from the collar, which is meant to grip.
- The magnets sit 6 mm apart through the wall, the distance the magnetic drive test is built around.
- 500 mL lies about 37 mm deep. All film is wet from 33 mm, because the hub of the reel keeps film at least 18 mm from the axis. That takes
  about 430 mL, and less in practice, because the reels take up room and raise the level.
- Four OpenReels take 170 of the 176 mm, with 0.8 mm of play on the core and 6 mm to the pipe.
- No straight line passes through a port. Light that bounces around the bends is what test 6 looks for.

## Limits of this version

- Four rods and nuts are awkward in a changing bag. The final tank needs a cap that closes by hand.
- It does not show how the parts stand up to chemistry. Leave printed offcuts and an epoxied magnet in used bleach-fix for a week.
