# 3. Drive box

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

The drive box hangs on the end wall of the bath, at the heater end. It holds the motor, the controller, the fan, the pump button and
the power jack. First you use the empty box to mark the openings in the bath wall. Then you glue the pump leg under the box, put
everything together on the table, and only in [chapter 4](mount.md) you screw the finished box to the bath.

## 3.1 Print the parts { #print }

About 17 hours in all: 270 g of PETG, 12 g of ABS and 47 g of TPU 95A. If you printed the
[ready sets](../printing.md#ready-sets-one-per-filament), you already have everything. The settings are on the
[3D printing](../printing.md#how-to-print) page.

| Picture | Part | Material | Pieces |
| --- | --- | --- | ---: |
| <img src="../../images/print/MotorHousing-Box.png" width="110" alt="Drive box"> | [Drive box](../print/MotorHousing-Box.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-MotorLid.png" width="110" alt="Motor lid"> | [Motor lid](../print/MotorHousing-MotorLid.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-ControllerLidStock.png" width="110" alt="Controller lid"> | [Controller lid](../print/MotorHousing-ControllerLidStock.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-CtlCoverStock.png" width="110" alt="Hinged controller cover"> | [Hinged controller cover](../print/MotorHousing-CtlCoverStock.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-MountWedge.png" width="110" alt="Wedge between the drive box and the bath wall"> | [Wedge between the drive box and the bath wall](../print/MotorHousing-MountWedge.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-JackSpacer.png" width="110" alt="Spacer for the DC jack"> | [Spacer for the DC jack](../print/MotorHousing-JackSpacer.step) | PETG | 1 |
| <img src="../../images/print/MotorHousing-ButtonSpacer.png" width="110" alt="Spacer for the pump button"> | [Spacer for the pump button](../print/MotorHousing-ButtonSpacer.step) | PETG | 1 |
| <img src="../../images/print/PumpHolder-Hanger.png" width="110" alt="Pump hanger, glued under the drive box"> | [Pump hanger, glued under the drive box](../print/PumpHolder-Hanger.step) | PETG | 1 |
| <img src="../../images/print/DrumAdapter-Star.png" width="110" alt="Drive star on the motor shaft"> | [Drive star on the motor shaft](../print/DrumAdapter-Star.step) | ABS | 1 |
| <img src="../../images/print/MotorHousing-MotorSpacer.png" width="110" alt="Spacer in front of the motor"> | [Spacer in front of the motor](../print/MotorHousing-MotorSpacer.step) | ABS | 1 |
| <img src="../../images/print/MotorHousing-MotorLidGasket.png" width="110" alt="Gasket of the motor lid"> | [Gasket of the motor lid](../print/MotorHousing-MotorLidGasket.step) | TPU 95A | 1 |
| <img src="../../images/print/MotorHousing-CtlLidGasket.png" width="110" alt="Gasket of the controller lid"> | [Gasket of the controller lid](../print/MotorHousing-CtlLidGasket.step) | TPU 95A | 1 |
| <img src="../../images/print/MotorHousing-ZkGasket.png" width="110" alt="Gasket of the controller"> | [Gasket of the controller](../print/MotorHousing-ZkGasket.step) | TPU 95A | 1 |
| <img src="../../images/print/ScrewPlug-FlushPlug.png" width="110" alt="Plug over a lid screw"> | [Plug over a lid screw](../print/ScrewPlug-FlushPlug.step) | TPU 95A | 6 |
| <img src="../../images/print/DrumAdapter-StarGuard.png" width="110" alt="Splash guard behind the star"> | [Splash guard behind the star](../print/DrumAdapter-StarGuard.step) | TPU 95A | 1 |
| <img src="../../images/print/DrumAdapter-StarSocket.png" width="110" alt="Star socket on the tank"> | [Star socket on the tank](../print/DrumAdapter-StarSocket.step) | TPU 95A | 1 |
| <img src="../../images/print/PumpHolder-Holder.png" width="110" alt="Pump holder"> | [Pump holder](../print/PumpHolder-Holder.step) | TPU 95A | 1 |

## 3.2 Melt in the threaded inserts { #inserts }

<figure markdown="span">
  ![Drive box, open side up, with the nine inserts in front of their holes](../images/steps/drive-box-inserts.png){ width="600" }
  <figcaption>The drive box, open side up, seen from the side that goes against the bath wall</figcaption>
</figure>

Do this first, while the box is empty: later the screws of the lids and the box go into these brass threads.

| Place | Insert | Pieces | What it holds |
| --- | --- | ---: | --- |
| A | M3 | 4 | Motor lid |
| B | M3 | 2 | Controller lid |
| C | M3 | 1 | Hinge screw of the controller cover |
| D | M4 | 2 | The box on the bath wall |

**You need:** the [insert kit](../bom.md), a soldering iron and one M3 and one M4 screw to test the threads.

!!! warning "Hot iron"
    The iron and the insert are hot enough to burn you. Let each insert cool before you touch it, and work with fresh air in the room.

1. Heat the soldering iron to about 240 °C. A clean conical tip that fits into the insert is enough.
2. Put an insert on its hole, the narrower end first, and set the tip of the iron into it.
3. Let the heat do the work: press lightly and guide the insert in **straight along the hole**. The two holes B are tilted, like the
   edge of the box there.
4. Stop when the insert is **flush with the plastic** or a hair below it. It must not stick out, or the lid will not close.
5. Pull the iron out straight and leave the insert alone until the plastic is hard. If it came up a little, press it flat with a cold
   metal object.
6. Do all nine: four A, two B, one C and two D.

**Check:** turn a screw into every insert by hand. It goes in easily and straight, and the insert does not turn with it.

## 3.3 Mark and cut the bath wall { #wall }

!!! note "Dimensions are for reference"
    They come from the CAD model. Baths and prints differ a little: hold the real parts in place and test that everything fits
    **before you drill or cut**.

The box sits inside the bath. The power jack and the pump button look out through one rectangular opening in the wall, and two screws
hold the box.

<figure markdown="span">
  ![Back wall of the drive box on the end wall of the bath, against the heater frame and 12.5 mm below the top edge](../images/steps/end-wall-mark.png){ width="600" }
  <figcaption>The end wall at the heater end, seen from inside the bath, with the heater frame on the right. Only the back wall of the box is drawn, the roller brackets and rods are left out</figcaption>
</figure>

**You need:** the empty box with its inserts, `MotorHousing-MountWedge`, a ruler, a marker, a 5 mm drill, a jigsaw or a rotary tool, a file and
safety glasses. For the test fit also the motor, `MotorHousing-MotorSpacer`, two M3x8 screws, `DrumAdapter-Star`, `DrumAdapter-StarSocket` and
the tank.

**Place the box**

1. Lay the wedge on the back of the box, over the two brass inserts, with its thicker edge up. It makes up for the slope of the bath wall.
2. Hold the box without lids against the end wall from inside and push it to the right **until it touches the heater frame**. The top
   edge of the higher part, where the motor goes, is **12.5 mm below the top edge of the bath**.
3. Check that the box is level: its top edge runs parallel to the top edge of the bath.

**Test fit with the tank**

The motor shaft must point exactly at the middle of the tank. Check it now: after cutting you cannot move the box any more.

<figure markdown="span">
  ![Left: star on the motor in the box. Right: orange socket in the end of the tank. A red line runs through both](../images/steps/test-fit.png){ width="680" }
  <figcaption>The same parts from two sides. Left: the star on the motor. Right: the socket in the tank. The red line is their common axis</figcaption>
</figure>

1. Put the motor into the box for the test: spacer on its front, two M3x8 screws from the front, star on the shaft. Nothing is
   connected yet.
2. Press the socket `DrumAdapter-StarSocket` onto the four pegs in the end of the tank.
3. Hold the box in its place on the wall, with the wedge behind it. Put the tank on the rollers so that the star goes into the socket.
4. Turn the tank slowly by hand, one full turn. The star must sit in the **middle of the socket**, and the tank must lie on all its tyres
   the whole time.
5. If the star presses to one side or lifts the tank, move the box a little until it sits in the middle. This is more important than
   the 12.5 mm and than touching the frame.

**Mark and cut**

1. Keep the box where it fitted. Reach into it and mark the two large round holes on the wall through its back. Draw along
   the top edge and the right edge of the box too. If the motor is in the way, take it out while somebody holds the box.
2. Take the box away and draw a rectangle of **37 x 17 mm** around the two circles. The jack and the button go through it together with
   their spacers.
3. Mark the two screw holes from the drawing below. If you moved the box in the test fit, move these marks by the same amount. The wedge shows
   the distance between the two holes.
4. Drill the two screw holes with the 5 mm drill.
5. Drill a hole in each corner of the rectangle, inside the line, then cut from hole to hole and file the edges smooth.
6. Take the star and the motor out of the box again. They go in for good at the end of this chapter.

<figure markdown="span">
  ![Rectangular opening and two screw holes with their distances from the top edge and the heater frame](../images/steps/end-wall-holes.png){ width="600" }
  <figcaption>Distances in mm from the top edge of the bath and from the heater frame</figcaption>
</figure>

**Check:** both spacers, `MotorHousing-JackSpacer` and `MotorHousing-ButtonSpacer`, fit through the opening side by side. With the box held in
place, you see the two round holes completely, and the brass inserts sit behind the screw holes.

## 3.4 Glue the pump leg under the box { #leg }

<figure markdown="span">
  ![Box standing upside down with the pump leg above it](../images/steps/pump-leg.png){ width="480" }
  <figcaption>The box stands upside down. The rib on the leg goes into the long groove in the bottom of the box</figcaption>
</figure>

**You need:** the empty box, `PumpHolder-Hanger`, [two-part epoxy](../bom.md), disposable gloves, fine sandpaper and some tape.

1. Turn the box upside down. Put the leg on without glue first: its rib drops into the groove, and the upright plate stands on the
   side of the back wall, the one with the round holes.
2. Roughen both surfaces lightly with sandpaper and wipe off the dust.
3. Mix the epoxy and spread a thin layer on the whole foot of the leg. Put a little into the groove too.
4. Press the leg on, wipe off the glue that comes out, and hold it in place with tape. Keep the glue out of the wire channel in the back
   wall.
5. Leave it until the epoxy is **completely hard**. Quick epoxy grips after a few minutes but needs much longer to reach its full
   strength: see the time on the package, or leave it overnight.

**Check:** the leg does not move when you pull on it, and it stands square to the bottom of the box.

## 3.5 Put on the pump { #pump }

<figure markdown="span">
  ![Pump, two screws and orange TPU holder in front of the leg under the box](../images/steps/pump-holder.png){ width="560" }
  <figcaption>From the left: pump, two screws, the TPU holder, the leg under the box</figcaption>
</figure>

**You need:** the pump, `PumpHolder-Holder` (TPU), two countersunk screws **M4x10**, two M4 nuts and a 2.5 mm hex key.

From now on the leg hangs below the box: work with the box on the edge of the table.

1. Put the two nuts into the hexagonal pockets on the back of the leg.
2. Lay the TPU holder on the front of the leg and screw it on with the two M4x10 screws. Their heads sink into the holder.
   The nuts go in without lock washers: the screws are only just long enough.
3. Press the pump onto the four soft posts of the holder until all four hold it.

<figure markdown="span">
  ![Box from behind with the pump cable drawn in red in the channel of the back wall](../images/steps/pump-cable.png){ width="480" }
  <figcaption>The box from behind. Red: the pump cable, up through the channel and into the box</figcaption>
</figure>

**Lead the cable into the box**

1. Lead the pump cable to the back of the box and lay it into the narrow channel in the back wall.
2. Push its end through the small hole at the top of the channel and pull it into the box. If the cable has a plug that does not fit,
   cut the plug off.

**Check:** the pump sits firmly, the screws do not stick out behind the leg, and the cable lies completely inside the channel, so that the
box can lie flat against the bath wall.

## 3.6 Put in the power jack and the button { #jack }

Now the parts inside the box. This is where everything goes:

<figure markdown="span">
  ![Drive box from above with numbers on the parts](../images/steps/drive-inside.png){ width="600" }
  <figcaption>The box from above: 1 pump button, 2 power jack, 3 lever connectors, 4 fan, 5 motor, 6 bay for the controller</figcaption>
</figure>

1. Push the 4 mm spacer onto the power jack and the 9 mm spacer onto the button, up to the flange.
2. Put both into the back wall **from outside**, wires first: the jack into the smaller hole near the middle, the button into the
   larger one.
3. Slide the nuts over the wires inside the box and tighten them. The spacers stay outside, between the flange and the wall.

**Check:** neither of them turns when you press the button or push the plug in.

## 3.7 Connect the power { #power }

!!! warning "Power supply unplugged"
    Leave the power supply unplugged while you connect the wires.

The connectors with levers (WAGO) sit in the pockets along the back wall. Strip each wire 11 mm, lift the lever, push the wire in up to
the stop and close the lever. No ferrules here, one wire per opening.

!!! warning "Plus and minus of the pump"
    The pump has no protection against swapped wires: the wrong polarity can damage it. Check which of its wires is plus before you
    connect it.

All connections of the box are in the [wiring diagram](#test) in step 3.10.

**You need:** the three lever connectors, red and black wire 0.75 mm², a wire stripper and cutters.

| Connector | Wires |
| --- | --- |
| Plus, 3 ways | Jack plus, button first wire, red wire to the controller |
| Minus, 3 ways | Jack minus, black wire to the controller, pump minus |
| Pump, 2 ways | Button second wire, pump plus |

1. Cut one red and one black wire (0.75 mm²), long enough to go through the opening in the middle wall and out of the controller bay.
2. Connect the wires as in the table and push the connectors into their pockets, levers where you can reach them.

**Check:** pull every wire lightly. None comes out, and no bare copper is visible.

## 3.8 Put in the fan and prepare its wires { #fan }

<figure markdown="span">
  ![Fan above its slot at the end wall of the box, two screws outside](../images/steps/fan.png){ width="480" }
  <figcaption>The fan goes down into its slot. The two screws go in from outside, left and right of the small hood</figcaption>
</figure>

**You need:** the fan with everything from its box (two fan screws and the adaptor cable that ends in **bare wires**; Noctua calls it
OmniJoin), two twin ferrules for 2 x 0.75 mm², a wire stripper and crimp pliers.

**Screw in the fan**

1. Slide the fan from above into its slot at the end wall, down to the stop. It must blow **into the box**: the arrow on its frame
   shows the direction. Keep its cable free.
2. Screw it on from outside with the **two screws from the fan box**, through the two holes in the wall. They cut their own thread in the
   fan.

**Prepare the wires**

<figure markdown="span">
  ![Red supply wire and yellow fan wire in one ferrule for DC+, two black wires in another for DC-](../images/steps/fan-wires.png){ width="640" }
  <figcaption>Each fan wire shares one twin ferrule with its supply wire</figcaption>
</figure>

1. Plug the adaptor cable onto the fan plug. You do not cut anything off the fan.
2. Lead the bare ends through the opening in the middle wall into the controller bay, next to the red and the black supply wire from
   [step 3.7](#power).
3. Find the two adaptor wires that continue the **yellow** (+24 V) and the **black** (minus) wire of the fan. Go by the position in the plug,
   the colours of the adaptor can differ. If there are more wires, insulate their ends: the fan runs at full speed without them.
4. Strip the ends to the length of the ferrule. The fan wires are thin: fold their stripped ends double.
5. Put the **red supply wire and the +24 V fan wire** together into one twin ferrule and crimp it.
6. Put the **black supply wire and the minus fan wire** together into the other one and crimp it.

**Check:** the fan turns freely, and no wire touches the blades. Two ferrules, one for plus and one for minus, are ready for the
controller, and no wire comes out when you pull on it.

## 3.9 Connect the controller and the motor { #controller }

Everything stays **open** in this step. The lids go on only after the test in [step 3.10](#test).

**You need:** the controller, `MotorHousing-ControllerLidStock`, `-ZkGasket`, the motor, ferrules, a wire stripper and crimp pliers.

<figure markdown="span">
  ![Back of the controller: three switches at the top left, current screw right of the heat sink, motor and power terminals at the bottom](../images/steps/controller-board.svg){ width="640" }
  <figcaption>The controller from the back. Drawing, not to scale: always go by the marks on your board</figcaption>
</figure>

1. Set the controller while you can reach the back of its board, **before the first power-on**. Next to the heat sink are three small
   switches: **1 OFF, 2 ON, 3 OFF** (8 microsteps). Set the blue current screw to about **0.7 A** as described in
   [Motor current](#current) below.
2. Lay the thin gasket under the rim of the controller and press the controller into the lid from above until it snaps in.
3. Lay the lid with the controller next to the box. Do not screw it on yet.
4. Take the two ferrules you prepared in [step 3.8](#fan). Screw the **plus pair into DC+** and the **minus pair into DC-** of the
   controller. On the board, at the green terminal, DC+ is marked **VIN** and DC- is marked **GND**.
5. Lay the motor next to the box and lead its cable through the opening in the middle wall. If the cable ends in a plug, cut it off.
6. Put a ferrule on each motor wire. These wires are much thinner than the ferrule: strip about 3 cm, twist the strands and fold them
   twice, so that four layers fill the ferrule, then crimp it.
7. Connect the motor to the blue terminal: black to **A+**, blue to **A-**, green to **B+**, red to **B-**. Read the marks: the
   terminals stand in the order **A+, A-, B-, B+**.

**Check:** pull lightly on every wire at the controller. None comes out. The switches are OFF, ON, OFF, and the current screw is at
about 0.7 A.

### Motor current { #current }

The current decides how strong the motor is and how hot it gets. A new controller can be set far too high for this motor.

!!! warning "Too much current softens the box"
    The motor sits in printed PETG, which becomes soft at about 70 to 80 °C. The motor itself would survive that, the box would not. Stay at
    about **0.7 A** and never go above **0.8 A**, even though the motor is rated for 1.2 A.

**With the scale on the board** (enough to start with)

1. Unplug the power supply.
2. With a small screwdriver turn the blue screw gently anticlockwise to its stop: this is **0**. Do not force it.
3. Turn it clockwise. **2 A** is at the top of the scale, so 0.7 A is about **one third of the way from 0 to 2 A**, as in the drawing above.

**With a multimeter** (exact, the scale is coarse)

Do this in [step 3.10](#test), after the first test has gone well.

1. Unplug the power supply and take the black motor wire out of **A+**.
2. Set the multimeter to **AC current** and plug its leads into **COM** and the **10 A** socket. Connect one lead to A+ and the other to the
   black wire, so that the current flows through the meter. Fix both so that they cannot slip off.
3. Plug in the power supply and let the motor turn steadily at about 75 rpm.
4. Turn the blue screw slowly until the meter shows **0.7 A**.
5. **Unplug the power supply first**, then take the meter out and put the black wire back into A+. If the meter comes off while the motor
   has power, the controller can be destroyed.

**Check with a full tank:** the tank turns without slipping. If it slips although it runs freely, turn the screw up in very small steps, up to
0.8 A at most. After the first hour look at the box: the motor must sit as firmly as before, with no dents under its screws.

**Rated current of the motor**

The rated current is the most the motor may get for long, not the value to run it at. It is in the data sheet of the motor as *current per phase*.

| | Current | Blue screw, from 0 towards 2 A |
| --- | --- | --- |
| **In PanterLA** | **0.7 A** | about one third of the way |
| Upper limit in the printed box | 0.8 A | a little less than half of the way |
| Rated current of the 17HE12-1204S | 1.2 A | a little more than half of the way |

You set the rated current in the same way, by the scale or with the multimeter. Use it **only with the motor on the bench**, on a metal
plate and away from printed parts, for example to test its full strength. Turn the screw **back to 0.7 A** before the motor goes into the box.

If you use another motor, look up its rated current first and never go above it. The limit of 0.8 A for the printed box stays.

## 3.10 Check the wiring and test everything { #test }

Do this while both lids are still off: now you can reach every wire.

!!! warning "Power supply unplugged"
    Leave the power supply unplugged until you have compared every row of the table.

**Compare every connection**

<figure markdown="span">
  ![Wiring diagram: power jack, pump button and pump on three lever connectors, controller with fan and motor](../images/steps/wiring.svg){ width="720" }
  <figcaption>All wires of the drive box. The button switches the plus wire of the pump</figcaption>
</figure>

| From | To | How |
| --- | --- | --- |
| Jack plus | Plus connector (3 ways) | Red wire |
| Jack minus | Minus connector (3 ways) | Black wire |
| Plus connector | Controller DC+ (VIN) | Red wire, in one twin ferrule with the +24 V wire of the fan |
| Minus connector | Controller DC- (GND) | Black wire, in one twin ferrule with the minus wire of the fan |
| Plus connector | Button, first wire | The button's own wire |
| Button, second wire | Pump plus | Pump connector (2 ways) |
| Pump minus | Minus connector | The pump's own wire |
| Motor black, blue, green, red | Controller A+, A-, B+, B- | One ferrule on each wire |

1. Go through the table row by row and follow each wire with your finger.
2. Look for bare copper outside a connector or a terminal, and for loose strands.
3. If you have a multimeter, measure between DC+ and DC- on the controller: in continuity mode it must not beep
   continuously. A short beep at the start is normal.

**Switch it on**

1. Lay the motor so that its shaft turns freely, and keep your fingers and all wires away from the fan.
2. Plug the power supply into the jack. The display of the controller lights up and the fan runs.
3. Turn the knob of the controller slowly to one side, then to the other: the shaft turns evenly in both directions. A new controller
   obeys only the knob, its **CW** and **CCW** buttons do nothing until you [set it up](use.md#controller). If yours is already set up,
   press **CW** instead, and **RUN/STOP** to stop.
4. Press the pump button for **one second** and press it again to stop: you hear the pump run. Do not let it run longer without water.
5. Unplug the power supply.

!!! danger "Something is hot, smells or stays dark"
    Unplug the power supply at once and compare the table again. Do not close the lids before everything works. Common faults and their
    causes are in [7. If something does not work](trouble.md).

**Check:** the controller, the fan, the motor and the pump all worked, and the power supply is unplugged again.

## 3.11 Close the controller lid { #controller-lid }

<figure markdown="span">
  ![Controller, thin gasket, controller lid and lid gasket above the drive box](../images/steps/controller-lid.png){ width="560" }
  <figcaption>From the top: controller, its thin gasket, the controller lid, the lid gasket, the box</figcaption>
</figure>

**You need:** the lid with the controller, `MotorHousing-CtlLidGasket`, two M3x8 screws and two plugs `ScrewPlug-FlushPlug`.

1. Lay the lid gasket on the box. Push the two tongues of the lid into the slots in the back wall, then lower the front.
2. Tighten the two M3x8 screws and press a plug onto each screw head.

**Check:** no wire is pinched under the lid, and the gasket shows an even edge all around.

## 3.12 Put on the hinged cover { #hood }

<figure markdown="span">
  ![Hinged cover on the closed controller lid, the long hinge screw in front of its hole](../images/steps/hood.png){ width="560" }
  <figcaption>The M3x50 screw goes through the hinge of the cover into the insert of the box (red line)</figcaption>
</figure>

**You need:** `MotorHousing-CtlCoverStock`, one M3x50 screw and a 2.5 mm hex key.

The cover goes on last, over the screws and plugs of the controller lid.

1. Lay the cover on the controller lid so that the hole in its hinge lines up with the hole in the ear of the box.
2. Push the M3x50 screw through both holes into the insert.
3. Tighten it only so far that the cover still moves easily.

**Check:** the cover opens and closes without catching on the controller or the plugs, and lies flat on the lid when closed.

## 3.13 Put in the motor { #motor }

<figure markdown="span">
  ![Motor with its white spacer above the open motor bay, two screws in front of the box](../images/steps/motor.png){ width="560" }
  <figcaption>The motor goes in from above with the white spacer on its front. The two M3x8 screws go in from the front</figcaption>
</figure>

**You need:** the motor that is already connected and tested, `MotorHousing-MotorSpacer` (ABS), two M3x8 screws and a 2.5 mm hex key.

1. Lay the spacer on the motor's front face so that its round opening sits over the raised ring of the motor.
2. Turn the motor so that its cable points to the lower corner, away from the lid.
3. Lower the motor with the spacer into the box from above. The open notches of the spacer slide over the two screw bosses inside the
   front wall, and the shaft comes out through the front.
4. From the front, put the two M3x8 screws through the holes and screw them into the motor. Do not overtighten: the spacer is thin.
5. Lay the rest of the motor cable next to the motor, away from the fan.

**Check:** the motor does not rock, the shaft turns freely by hand, and the screw heads do not stick out of the front.

## 3.14 Close the motor lid { #lid }

<figure markdown="span">
  ![Plugs, screws, motor lid and gasket above the four inserts of the box](../images/steps/motor-lid.png){ width="560" }
  <figcaption>1 plug, 2 screw M3x8, 3 motor lid, 4 gasket, 5 brass insert in the box. The red lines show where each screw goes</figcaption>
</figure>

**You need:** `MotorHousing-MotorLid`, `MotorHousing-MotorLidGasket`, four M3x8 screws, four plugs `ScrewPlug-FlushPlug` and a 2.5 mm hex key.

1. Find the four **brass inserts** (5) in the corners of the motor bay. You melted them in at the start, places A in
   [step 3.2](#inserts).
2. Lay the gasket (4) on the edge of the box. The inserts stay free.
3. Put the lid (3) on. Its round cutout closes the opening above the motor shaft.
4. Put the four **M3x8 screws** (2) through the holes in the lid and turn each one into its insert by hand first. Then tighten them
   crosswise, a little at a time.
5. Press a **plug** (1) into each hole, onto the screw head, until it is level with the lid. The plugs keep water out of the screw holes.

<figure markdown="span">
  ![Closed drive box with four orange plugs in the motor lid](../images/steps/motor-lid-closed.png){ width="480" }
  <figcaption>Finished: all four screws are in, and a plug sits in every hole</figcaption>
</figure>

**Check:** the lid lies flat, you see four plugs and no open screw hole, and the shaft still turns freely.

## 3.15 Put on the star { #star }

<figure markdown="span">
  ![Star and orange guard ring in front of the motor shaft of the closed drive box](../images/steps/star.png){ width="560" }
  <figcaption>The box is closed, only the motor shaft sticks out. The ring goes onto the star, then both go onto the shaft</figcaption>
</figure>

The star turns the tank. The soft ring behind it keeps splashes away from the motor.

1. Push the ring `DrumAdapter-StarGuard` onto the back of the star `DrumAdapter-Star`, narrow side first, up to the teeth. It holds by
   friction.
2. Turn the star so that the flat side of its hole matches the flat side of the motor shaft.
3. Push the star straight onto the shaft. Support the motor from behind if you need force, and do not hit it.

**Check:** the star does not slip on the shaft, and the ring does not rub on the box when you turn it.

The drive box is finished. Next, [screw it to the bath](mount.md).
