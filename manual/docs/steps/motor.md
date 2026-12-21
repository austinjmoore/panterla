# 1. Motor into the housing

!!! note "Draft"
    Written from the CAD model; not yet checked on a real build.

<model-viewer src="../../models/step-motor.glb" camera-controls touch-action="pan-y" shadow-intensity="0.6"
  alt="Motor housing with the stepper motor, the white spacer and two M3 screws"></model-viewer>

## You need

| Part | Pieces | From |
| --- | ---: | --- |
| `MotorHousing-Box`, printed | 1 | [Print](../printing.md#files) |
| `MotorHousing-MotorSpacer`, printed in ABS | 1 | [Print](../printing.md#files) |
| Stepper motor NEMA 17, 30 mm (17HE12-1204S) | 1 | [Buy](../bom.md#buy) |
| Screw M3x8, socket head | 2 | [Buy](../bom.md#buy) |
| Hex key 2.5 mm | 1 | tool |

## Do

1. Lay the spacer on the motor's front face so that its round opening sits over the motor's centre boss.
2. Turn the motor so that its cable connector points to the lower corner, away from the lid.
3. Lower the motor with the spacer into the motor bay from above. The open notches of the spacer slide over the two screw bosses
   on the inside of the front wall; the motor's centre boss goes into the round recess, and the shaft comes out through the front.
4. From the front, put the two M3x8 screws through the counterbored holes and screw them into the motor. Tighten until the screw
   heads sit in their counterbores; do not overtighten, the spacer is thin.

## Check

- The motor sits flat against the spacer and the spacer against the wall; it does not rock.
- The shaft turns freely by hand and does not touch the housing.
- The screw heads do not stick out of the front face.
