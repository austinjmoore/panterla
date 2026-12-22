# 1. Frame

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

The frame holds the six bottles and the heater in the bath. It is made of four printed modules. Start with the smallest one, the
heater frame: it shows in one short print whether your sous vide stick fits, before you print the rest. In this manual the **heater end**
is the end of the bath with the heater and the drive box, and the **far end** is the opposite one.

**You need**

| Part | Pieces | From |
| --- | ---: | --- |
| Heater frame, printed in PETG | 1 | [BottleFrame-HeaterBody.step](../print/BottleFrame-HeaterBody.step) |
| Bottle frame, far end, printed in PETG | 1 | [BottleFrame-LeftBody.step](../print/BottleFrame-LeftBody.step) |
| Bottle frame, middle module, printed in PETG | 2 | [BottleFrame-Body.step](../print/BottleFrame-Body.step) |
| Sous vide stick, sleeve at most Ø60 mm | 1 | [Parts](../bom.md) |
| Bottle, 600 ml, for a test fit | 1 | [Parts](../bom.md) |
| Bath: plastic box | 1 | [Parts](../bom.md) |
| End spacer, printed in PETG | 1 | [StorageBox-LeftClampSpacer.step](../print/StorageBox-LeftClampSpacer.step) |
| Screw M4x16, countersunk | 5 | [Parts](../bom.md) |
| Nut M4 with lock washer | 5 | [Parts](../bom.md) |
| PETG filament, 1.75 mm, for the pins | about 1 m | left over from the spool |
| Turbo (jet flame) lighter | 1 | tool |
| Flat metal object to press with, for example the side of a spanner | 1 | tool |
| Flush cutters | 1 | tool |
| Ruler, marker | 1 | tools |
| Drill with a 5 mm bit | 1 | tool |
| Hex key 2.5 mm, 7 mm spanner | 1 | tools |

## 1.1 Print the heater frame { #print }

<figure markdown="span">
  ![Heater frame on the print bed, plate down](../images/steps/heater-frame-print.png){ width="300" }
  <figcaption>On the print bed: plate down, open side up</figcaption>
</figure>

1. Measure the sleeve of your stick, the part that goes into the water. If it is thicker than 60 mm, it does not fit this frame:
   take another stick before you print.
2. Print one heater frame: PETG, 100 % infill, no supports, exactly as the file lies. It takes about 2.5 hours and 86 g; all
   settings are on the [3D printing](../printing.md#how-to-print) page.
3. Let it cool, take it off the bed and remove any strings and burrs from the edge of the round opening.

## 1.2 Test-fit the heater { #fit }

<figure markdown="span">
  ![The heater above the frame and in the frame](../images/steps/heater-frame-fit.png){ width="360" }
  <figcaption>The sleeve must pass through the round opening</figcaption>
</figure>

Push the sleeve of the stick through the round opening of the frame. If it passes through, the frame is good; there is nothing else
to test. If the stick has a clamp, take it off first.

If it does not pass, scrape the edge of the opening clean and try again: that side lay on the print bed, and a squashed first layer
makes the opening a little smaller.

When the heater fits, print the other three modules.

## 1.3 Print the bottle frames { #bottles }

1. Print one far end and two middle modules: PETG, 100 % infill, no supports, exactly as the files lie. It takes about 8.5 hours
   and 270 g in all.
2. Remove strings and burrs from the openings. Push a piece of 1.75 mm filament through every small hole in the side walls; clear
   the tight ones with a 2 mm drill.

**Check:** hold a module with the plate up and lower a bottle into each half of the opening. It slides in without force.

## 1.4 Join the four frames { #join }

<figure markdown="span">
  ![Far end, two middle modules and the heater frame in a row, plates down](../images/steps/frames-apart.png){ width="560" }
  <figcaption>From front to back: far end, two middle modules, heater frame</figcaption>
</figure>

The frames are riveted together with pieces of printing filament: no glue and no screws. Each piece goes through the holes of two
neighbouring walls, and its melted ends become the rivet heads.

<figure markdown="span">
  ![Section through a filament rivet in four stages](../images/steps/filament-pin.svg){ width="640" }
</figure>

!!! warning "Hot plastic and metal burn"
    Work slowly, on a surface that does not burn, with fresh air in the room. Do not touch the molten plastic, and remember that
    the metal gets hot too. Keep the flame on the filament and away from the frame.

Lay the frames out in the order of the picture, all high walls on the same side, and start with two neighbouring ones. There are 8
rivets between two bottle frames and 4 at the heater frame, 20 in all.

1. Line up the holes of the two frames, cut a piece of filament about 4 cm long and push it through both walls.
2. Melt the end on one side with the lighter and flatten it at once with the metal object, so that it becomes a rivet head in the
   recess around the hole.
3. Pull the filament from the other side so that the head sits tight, and cut it off flush with the wall.
4. Press the two frames firmly together. Heat the cut end with the lighter and flatten it with the metal object in the same way.
5. **Keep the frames pressed together until the plastic is hard**, otherwise the rivet stays loose.
6. Do the other holes of this joint in the same way, then add the next frame.

**Check**

- There is no gap between the side walls and the frame does not rock on the table.
- Turn the frame over, plates up: the bottles still go in without force.

<figure markdown="span">
  ![The finished frame, plates up](../images/steps/frames-joined.png){ width="560" }
  <figcaption>The finished frame, plates up, as it sits in the bath</figcaption>
</figure>

## 1.5 Mark the holes on the bath wall { #mark }

!!! note "Dimensions are for reference"
    They come from the CAD model. Baths and prints differ a little: hold the real parts in place and test that everything fits
    **before you drill or cut**.

<figure markdown="span">
  ![Frame against the rear wall of the bath, 40 mm below the top edge of the box, three holes to mark](../images/steps/mark-rear-wall.png){ width="640" }
  <figcaption>Inside of the bath, looking at the rear wall: 40 mm from the top edge of the box to the top of the frame</figcaption>
</figure>

The frame does not stand on the bottom of the bath: it hangs on **five screws**, three in the rear wall and one in each end wall. Use the frame itself as the template for the holes.

1. Put the frame into the empty box, plates up, with its high walls flat against one long wall. This is now the rear wall.
2. Slide the frame along the wall until the heater frame touches the end wall. A gap of about 1.5 mm stays at the other end; a
   printed spacer fills it later.
3. Measure with a ruler from the **top edge of the box** down to the top of the frame: **40 mm**. Set the same height at both ends
   of the frame, so that it hangs level.
4. Hold the frame there, or fix it with tape, and mark with a marker, through the holes in the frame:
    - **three holes in the rear wall** (2, 3 and 4 in the picture below);
    - **one hole in the end wall at the heater end** (1), through the side of the heater frame;
    - **one hole in the end wall at the far end** (5), through the side of the last bottle frame.
5. Take the frame out. There must be five marks: three at the back, one at the heater end, one at the far end.

<figure markdown="span">
  ![The bath from above with the places of the five screws](../images/steps/five-screws.png){ width="560" }
  <figcaption>From above: screw 1 at the heater end, 2 to 4 in the rear wall, 5 at the far end</figcaption>
</figure>

**Check:** the three marks on the rear wall are in one line, about 48 mm below the top edge of the box.

## 1.6 Drill the holes { #drill }

1. Drill all five marks, three in the rear wall and one in each end wall, with a **5 mm** bit. Hold a piece of wood behind the wall and do not press hard, so that the plastic does
   not crack.
2. Remove the burrs and the chips.

**Check:** put the frame back in its place: all five holes line up with the holes in the frame.

## 1.7 Screw the frame to the bath { #screw }

<figure markdown="span">
  ![The frame screwed into the bath](../images/steps/frame-in-bath.png){ width="560" }
  <figcaption>The frame in the bath; the other holes in the box are made in later chapters</figcaption>
</figure>

1. Put the frame back into the box and push the five M4x16 screws through it **from the inside**: three through the rear
   wall, one through the end wall at the heater end and one at the far end. The heads sit in the recesses of the frame.
2. On screw 5, at the far end, put the thin printed spacer between the frame and the wall.
3. On the outside, put a lock washer and a nut on each screw. Do them all up by hand first, then tighten them.

The holes need no seal: they are above the water.

**Check:** the frame sits firmly on the rear wall and on both end walls and does not move, and no screw head sticks out into the bottle openings.
