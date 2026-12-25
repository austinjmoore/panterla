# Control board: specification, draft 1

Replaces the ZK-SMC02 controller and, if the heat allows, the fan. There is no schematic yet: the outline depends on the new drive box.

## What it does

- Turns the tank at 25 to 80 rpm, 75 by default, two turns each way, with soft starts and stops.
- Runs step timers for a process, with a beep and a countdown at the end of each step. Presets are editable.
- Shows and logs the temperature of the bath and of one bottle.
- Switches the pump, if the machine keeps one.

It does **not** switch the sous vide stick. No mains voltage comes near this board.

## Main parts

| Block | Choice | Why |
| --- | --- | --- |
| Processor | ESP32-S3-WROOM-1 | Built-in USB for programming, Wi-Fi for reading logs (off by default) |
| Motor interface | Level shifting for speed (PWM), direction and pulse feedback, plus a switched 24 V feed | The motor has its own driver inside, so the board needs none |
| 3.3 V supply | AP63203WU, JLCPCB [C780769](https://jlcpcb.com/partdetail/DiodesIncorporated-AP63203WU7/C780769) | Takes 24 V directly; 2 A output against the 0.5 A the processor module needs |
| Temperature | Two DS18B20 waterproof probes | Cheap, sealed, and long wires are fine |
| Display and input | 128 x 64 OLED, rotary knob with push, one start/stop button | Usable without a phone |
| Pump switch | N-channel MOSFET with flyback diode, 2 A | Leave unpopulated if the pump goes |
| Sound | Small buzzer | Step alarms |

JLCPCB can assemble the AP63203. Its stock and price have not been checked.

## Power

- 24 V DC, 2 A supply, through the present 5.5 x 2.5 mm jack.
- Reverse polarity protection, a resettable fuse and a surge clamp at the input.
- At least 100 µF next to the motor connector.

## Motor

A brushless geared motor replaces the stepper. Turning the tank needs steady torque at about 75 rpm, not exact positions, and the
stepper's one advantage was a ready-made controller that this board replaces.

- **Candidate:** [NFP-JGB37-3525-CE, 24 V, 50:1](https://microdcmotors.com/product/dc-electric-gear-motors-model-nfp-jgb37-3525-ce): rated 85 rpm
  and 0.7 Nm at up to 0.4 A, about $28. Speed, direction and pulse wires; driver built in.
- **Why brushless:** the motor reverses well over 1,000 times an hour, which is hard on brushes.
- **Torque:** the rating is about three times the estimated slip torque of the magnetic drive, so the magnets slip before the motor stalls.
- **Reversing:** slow to a stop, wait, change direction, then speed up. Never switch direction at speed: play in the gears would knock.
- **Counting turns:** use the motor's pulse output. Being a few degrees out does not matter.
- **Safe start:** the 24 V feed to the motor stays off until the firmware is running.

Check on a sample before the box is modelled: body length (not stated by the seller), noise, how slowly it runs smoothly, how it behaves
when reversed, and pulses per turn. The output shaft is off centre, which the box must allow for.

## Temperature

A DS18B20 is only good to ±0.5 °C as bought, and C-41 developer needs ±0.15 °C. Compare each probe with a trusted thermometer at 38 °C and
store the correction. The board reports the temperature; the sous vide stick still controls it.

The bottle probe should sit in a spare bottle of plain water in the frame, not in the chemistry. This costs one of the six bottle places
but keeps metal and cable out of the developer.

## Pin plan

| Function | GPIO |
| --- | --- |
| Motor speed (PWM), direction | 4, 5 |
| Motor 24 V feed | 6 |
| Motor pulse input | 7 |
| Display SDA, SCL | 8, 9 |
| Knob A, B, push | 10, 11, 12 |
| Start/stop button | 13 |
| Temperature probes (shared line) | 14 |
| Pump switch | 21 |
| Buzzer | 47 |
| USB D-, D+ | 19, 20 |

GPIO 0, 3, 45 and 46 set the start-up mode and are left free, as are 35 to 37, which some module versions use for memory.

## Open points

1. Does the pump stay? It decides the supply size and one connector.
2. Outline, screw holes and connector side: after the drive box.
3. Can the fan go? Measure the closed box after an hour with the new motor.
4. Coat the board against humidity, or seal the box completely.
