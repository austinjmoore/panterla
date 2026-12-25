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
| Motor driver | [TMC2209](https://www.analog.com/en/products/tmc2209.html), QFN-28, JLCPCB [C2150710](https://jlcpcb.com/partdetail/2242757-TMC2209_LAT/C2150710) | Quiet; current set in software; cuts the current when the motor stands still |
| 3.3 V supply | AP63203WU, JLCPCB [C780769](https://jlcpcb.com/partdetail/DiodesIncorporated-AP63203WU7/C780769) | Takes 24 V directly; 2 A output against the 0.5 A the processor module needs |
| Temperature | Two DS18B20 waterproof probes | Cheap, sealed, and long wires are fine |
| Display and input | 128 x 64 OLED, rotary knob with push, one start/stop button | Usable without a phone |
| Pump switch | N-channel MOSFET with flyback diode, 2 A | Leave unpopulated if the pump goes |
| Sound | Small buzzer | Step alarms |

TMC2209 and AP63203 are parts JLCPCB can assemble. Stock and prices have not been checked.

## Power

- 24 V DC, 2 A supply, through the present 5.5 x 2.5 mm jack.
- Reverse polarity protection, a resettable fuse and a surge clamp at the input.
- At least 100 µF next to the motor driver. The driver is specified to 29 V, so the surge clamp alone may not protect it: check this in the
  schematic.

## Motor

- Motor: STEPPERONLINE 17HE15-1504S, 1.5 A, 2.3 Ω per phase.
- Sense resistors 0.15 Ω, which cap the current near 1.3 A RMS.
- Start at 1.0 A RMS when turning and half of that when standing still. Estimated motor heat: about 4.6 W turning, 1.2 W standing.
  The present setup makes about 7 W.
- The motor must be stronger than the magnetic drive, so that the magnets slip first. Set the final current after the bench test.
- The driver's enable input is pulled to "off", so the motor stays off until the firmware is running.

## Temperature

A DS18B20 is only good to ±0.5 °C as bought, and C-41 developer needs ±0.15 °C. Compare each probe with a trusted thermometer at 38 °C and
store the correction. The board reports the temperature; the sous vide stick still controls it.

The bottle probe should sit in a spare bottle of plain water in the frame, not in the chemistry. This costs one of the six bottle places
but keeps metal and cable out of the developer.

## Pin plan

| Function | GPIO |
| --- | --- |
| Motor STEP, DIR, ENABLE | 4, 5, 6 |
| Motor driver UART TX, RX | 17, 18 |
| Motor driver DIAG | 7 |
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
