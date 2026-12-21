# 1. Frame

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

The frame holds the six bottles and the heater in the bath. It is made of four printed modules. Start with the smallest one, the
heater frame: it shows in one short print whether your sous vide stick fits, before you print the rest.

**You need**

| Part | Pieces | From |
| --- | ---: | --- |
| Heater frame, printed in PETG | 1 | [BottleFrame-HeaterBody.step](../print/BottleFrame-HeaterBody.step) |
| Sous vide stick, sleeve at most Ø60 mm | 1 | [Parts](../bom.md) |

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
  <figcaption>Turn the frame over, plate up, and lower the heater into it from above</figcaption>
</figure>

!!! warning "Keep the heater unplugged"
    This is a dry test. Never switch the stick on outside the water.

1. If your stick has a clamp, take it off: the frame holds the stick instead.
2. Turn the frame over and stand it on a table with the **plate up**. Hold it with one hand.
3. Lower the stick through the round opening, straight down, until it stands on the table.

**Check**

- The sleeve slides through under its own weight or with a light push, and comes out again just as easily. The opening is 60.8 mm:
  a Ø60 mm sleeve has about 0.4 mm of play all around.
- The stick stands on the table and does not hang on the frame: in the bath it stands on the floor in the same way.
- A thinner stick goes in with more play. That is fine.

**If it does not go in**

- **It catches at the edge:** scrape the edge of the opening clean. That side lay on the print bed, and a squashed first layer
  makes the opening a little smaller.
- **It is tight all the way:** do not force it. Measure the opening; if it is much smaller than 60.8 mm, check the flow and the
  scale in the slicer and print the frame again.

When the heater fits, print the other parts of the frame.
