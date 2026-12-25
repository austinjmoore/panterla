# Rollers on pool cleaner bearings

Eight Polaris C60 type wheel bearings, each with a thin printed TPU tire, replace the eight printed tyres. The tires turn on the
bearings and the rods stay still, so nothing turns in the PETG brackets any more. The brackets and rods do not change. Not built or tested yet.

| | Original tyre | C60 type bearing |
| --- | --- | --- |
| Outside diameter | 28.0 mm | listed as [1-1/8" (28.6 mm)](https://www.sparesbarn.com/products/4-x-wheel-280-ball-bearings-for-polaris-180-280-pool-cleaner-part-c-60-c60) |
| Contact width | 16 mm | listed as 1/4" (6.4 mm), 8 mm with the tire |
| Bore | grips the 10 mm rod | listed as 5/8" (15.9 mm), so it needs the collar below |
| Material | TPU | plastic rings, stainless balls, TPU tire |

With the tire, each roller is about 31.4 mm across, so the tank sits about 2.4 mm higher. The new drive box will place the motor shaft
to match. On the original machine the star would sit that much too low, so test the rollers without the drive.

**Print**, all in TPU 95A:

- 8 x [Rollers-BearingCollar.step](print/Rollers-BearingCollar.step), between the rod and the bearing
- 8 x [Rollers-Tire.step](print/Rollers-Tire.step), stretched over the bearing; a small lip on each side keeps it on

Listings disagree a little on size, so measure a bearing first. If yours differs, change the values at the top of
[collar.py](collar.py) and [tire.py](tire.py) and run them again.

## Try it before relying on it

1. Fit one collar, bearing and tire. The bearing must spin freely, the collar must grip the rod and the bearing, and the tire must not
   rub on the inner ring or creep off.
2. Put four on each rod and lay a full tank on them. It should turn with a light push, and the rods should stay still.
3. Listen for rattle, and look for wear on the tires after an hour.
4. Check that a tire resting against the raised ring still stops the tank from sliding, now also **towards** the drive, because the
   magnets pull that way.

If the bearings turn out too noisy or wear out, the fallback is plastic sleeve bearings in new brackets, such as igus
[iglide H370](https://www.igus.com/info/iglide-material-h370).
