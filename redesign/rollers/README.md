# Rollers on pool cleaner bearings

Eight Polaris C60 type wheel bearings replace the eight printed tyres. The tank rolls on the bearings and the rods stay still, so
nothing turns in the PETG brackets any more. The brackets and rods do not change. Not built or tested yet.

| | Original tyre | C60 type bearing |
| --- | --- | --- |
| Outside diameter | 28.0 mm | listed as [1-1/8" (28.6 mm)](https://www.sparesbarn.com/products/4-x-wheel-280-ball-bearings-for-polaris-180-280-pool-cleaner-part-c-60-c60) |
| Contact width | 16 mm | listed as 1/4" (6.4 mm) |
| Bore | grips the 10 mm rod | listed as 5/8" (15.9 mm), so it needs the collar below |
| Material | TPU | plastic rings, stainless balls |

The tank would sit about 0.4 mm higher, which the magnetic drive should tolerate.

**Print:** 8 x [Rollers-BearingCollar.step](print/Rollers-BearingCollar.step) in TPU 95A. Listings disagree a little on size, so measure
a bearing first. If the bore is not 15.9 mm, change the value at the top of [collar.py](collar.py) and run it again.

## Try it before relying on it

1. Fit one collar and bearing. The bearing must spin freely, and the collar must grip both the rod and the bearing.
2. Put four on each rod and lay a full tank on them. It should turn with a light push, and the rods should stay still.
3. Listen for rattle, and look for marks on the tank after an hour. If there are any, a thin TPU band around each bearing would help, but
   it raises the tank further.
4. Check that a bearing resting against the raised ring still stops the tank from sliding, now also **towards** the drive, because the
   magnets pull that way.

If the bearings turn out too noisy or hard, the fallback is plastic sleeve bearings in new brackets, such as igus
[iglide H370](https://www.igus.com/info/iglide-material-h370).
