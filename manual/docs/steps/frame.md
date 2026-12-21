# 1. Frame

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

The frame holds the six bottles and the heater in the bath. It is made of four printed modules. Start with the smallest one, the
heater frame: it shows in one short print whether your sous vide stick fits, before you print the rest.

**You need**

| Part | Pieces | From |
| --- | ---: | --- |
| Heater frame, printed in PETG | 1 | [BottleFrame-HeaterBody.step](../print/BottleFrame-HeaterBody.step) |
| Bottle frame, left end, printed in PETG | 1 | [BottleFrame-LeftBody.step](../print/BottleFrame-LeftBody.step) |
| Bottle frame, middle module, printed in PETG | 2 | [BottleFrame-Body.step](../print/BottleFrame-Body.step) |
| Sous vide stick, sleeve at most Ø60 mm | 1 | [Parts](../bom.md) |
| Bottle, 600 ml, for a test fit | 1 | [Parts](../bom.md) |
| PETG filament, 1.75 mm, for the pins | about 25 cm | left over from the spool |
| Soldering iron, flush cutters | 1 | tools |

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

When the heater fits, print the other three modules.

## 1.3 Print the bottle frames { #bottles }

1. Print one left end and two middle modules: PETG, 100 % infill, no supports, exactly as the files lie. It takes about 8.5 hours
   and 270 g in all.
2. Remove strings and burrs from the openings. Push a piece of 1.75 mm filament through every small hole in the side walls; clear
   the tight ones with a 2 mm drill.

**Check:** hold a module with the plate up and lower a bottle into each half of the opening. It slides in without force.

## 1.4 Join the four frames { #join }

<figure markdown="span">
  ![Left end, two middle modules and the heater frame in a row, plates down](../images/steps/frames-apart.png){ width="560" }
  <figcaption>From front to back: left end, two middle modules, heater frame</figcaption>
</figure>

The modules are joined with short pins of printing filament: no glue and no screws. The pin holes have a small recess on the inside
of each module, and the melted ends of the pin fill it like rivet heads.

1. Stand the four modules on a flat table with the **plates down**, in the order of the picture, all high walls on the same side.
   The left end has pin holes in one side wall only; that wall faces the middle module.
2. Push the modules together: the side walls touch and the high walls make one straight line.
3. Cut 20 pieces of filament: 16 of about 9 mm for the joints between the bottle frames, 8 in each joint, and 4 of about 11 mm for
   the heater frame, whose wall is thicker.
4. Put **all** the pins in before you melt any. About 2 mm must stick out on each side.
5. Melt the ends with a soldering iron at about 250 °C: press each end gently into its recess, first on one side, then on the
   other. Hold the walls together until the pin is hard. Work in a well-ventilated room and keep the tip off the walls.
6. Cut off anything that stands out of the wall, so that the bottles do not catch on it.

<figure markdown="span">
  ![Section through a pin: filament through both walls, then its ends melted flush](../images/steps/filament-pin.svg){ width="520" }
</figure>

**Check**

- There is no gap between the side walls and the frame does not rock on the table.
- Turn the frame over, plates up: the bottles and the heater still go in without force.

<figure markdown="span">
  ![The finished frame, plates up](../images/steps/frames-joined.png){ width="560" }
  <figcaption>The finished frame, plates up, as it sits in the bath</figcaption>
</figure>
