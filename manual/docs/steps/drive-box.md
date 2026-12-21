# 3. Drive box

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

The drive box hangs on the end wall of the bath, at the heater end. It holds the motor, the controller, the fan, the pump button and
the power jack.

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

## 3.3 Put in the motor { #motor }

<model-viewer src="../../models/step-motor.glb" camera-controls touch-action="pan-y" shadow-intensity="0.6"
  alt="Motor housing with the stepper motor, the white spacer and two M3 screws"></model-viewer>

**You need**

| Part | Pieces | From |
| --- | ---: | --- |
| `MotorHousing-Box`, printed | 1 | [Print](../printing.md#files) |
| `MotorHousing-MotorSpacer`, printed in ABS | 1 | [Print](../printing.md#files) |
| Stepper motor NEMA 17, 30 mm (17HE12-1204S) | 1 | [Buy](../bom.md#buy) |
| Screw M3x8, socket head | 2 | [Buy](../bom.md#buy) |
| Hex key 2.5 mm | 1 | tool |

**Do**

1. Lay the spacer on the motor's front face so that its round opening sits over the motor's centre boss.
2. Turn the motor so that its cable connector points to the lower corner, away from the lid.
3. Lower the motor with the spacer into the motor bay from above. The open notches of the spacer slide over the two screw bosses
   on the inside of the front wall; the motor's centre boss goes into the round recess, and the shaft comes out through the front.
4. From the front, put the two M3x8 screws through the counterbored holes and screw them into the motor. Tighten until the screw
   heads sit in their counterbores; do not overtighten, the spacer is thin.

**Check**

- The motor sits flat against the spacer and the spacer against the wall; it does not rock.
- The shaft turns freely by hand and does not touch the housing.
- The screw heads do not stick out of the front face.
