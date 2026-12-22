# 6. Using it

!!! note "Draft"
    The controller settings are those of the built machine; the session is not yet checked step by step.

PanterLA keeps the bath and the bottles at process temperature and turns the tank back and forth. You pour the chemistry in and out
by hand: lift the tank off, open it, pour, close it and lay it back.

!!! danger "Water and mains power"
    The sous vide stick runs on mains power in the water. Plug it only into a socket protected by a residual current device (RCD).
    **Unplug it before you put your hands into the water**, always. During the session your hands stay out of the water: you hold the
    tank by its upper part and the bottles by their caps. Never run the stick or the pump without water.

## 6.1 Set up the controller once { #controller }

The controller turns the tank **2 turns forward, pauses, 2 turns back, pauses**, again and again, and starts and stops as gently as it
can. It keeps its settings when it is switched off, so you do this only once. The switches and the current are on the back of
the controller board: you set them in [step 3.9](drive-box.md#controller), before the lid is closed. The settings you can change at
any time under the hinged cover. The values are those of the built machine; the controller manual is the ZK-SMC02 one.

**Switches and current (power supply unplugged)**

The three small switches S1 to S3 and the blue current screw sit on the board of the controller, next to the heat sink.

| S1 | S2 | S3 | Microsteps |
| --- | --- | --- | --- |
| **OFF** | **ON** | **OFF** | **8**, so one turn of the motor is 1600 steps |

Set the current screw to about **0.7 A**: enough to turn a full tank without overheating the printed box around the motor. How to do
it, by the scale or with a multimeter: [Motor current](drive-box.md#current).

**Settings (power supply plugged in)**

1. **Hold the knob pressed for 3 seconds**: the display shows `F-01` and you are in the settings.
2. **Turn the knob** to pick a setting and **press it** to open its value. **Turn** to change the value, or press again to set one
   digit at a time, which is faster for long numbers. `F-02` and `F-04` have a high part `Hxxx` and a low part: press the knob to switch.
3. Press **RUN/STOP** to go back to the list, and set the next one.
4. When all are set, **hold the knob pressed for 3 seconds** again: the settings are saved.

| Setting | Value | What it does |
| --- | --- | --- |
| `F-01` | `P06` | Forward, pause, reverse, pause, again and again |
| `F-09` | `160` | Steps for one turn divided by 10: 200 full steps x 8 microsteps = 1600, matches the switches |
| `F-02` | `3200` | Forward: 2 turns (high part `H000`, low part `3200`) |
| `F-04` | `3200` | Reverse: 2 turns |
| `F-03` | `75.0` | Forward speed, rpm |
| `F-05` | `75.0` | Reverse speed, rpm |
| `F-07` | `0.4` | Pause after forward, seconds: the liquid settles before the tank turns back |
| `F-08` | `0.4` | Pause after reverse, seconds |
| `F-06` | `----` | Loop without end until you press RUN/STOP. If your controller does not offer `----`, set `9999`: that is many hours |
| `F-10` | `1` | Second line of the display counts the cycles |
| `F-11` | `0` | RUN/STOP slows down before it stops |
| `F-12` | `001` | **Slowest start and stop.** Gentle on the film and on the drive; the default `020` knocks at every change of direction |
| `F-13` | `001` | Address, leave it |

**Check:** press **CW**. The star turns 2 turns one way, slows down, stops briefly, turns 2 turns back, and so on. **RUN/STOP** slows
it down and stops it. Do not turn the knob while it runs: in this mode the knob changes the speed.

## 6.2 Get ready { #ready }

!!! danger "Water level: never near the motor shaft"
    The water line must **never come near the motor shaft**. The shaft passes through the wall of the drive box, and water that
    reaches it runs along it into the motor.

    - **Your mark is the soft ring behind the star** (`DrumAdapter-StarGuard`): the water stays **below its lower edge**, always.
      The shaft is only about 1.5 cm above that edge.
    - In practice: the water covers the two steel rods of the rollers by **at most 1 cm**, measured with the tank, the bottles and
      the stick in the bath, and it reaches the **MIN** mark of the sous vide stick.
    - The level rises when you lay the tank in. Mark the right level on the inside of the bath once, fill to the mark every time,
      and never top up above it.
    - Too high? Take water out before you switch anything on.

1. Fill the bath with water to just over the steel rods, at most 1 cm above them and below the soft ring behind the star, with
   the bottles standing in their frame. The water must reach the **MIN** mark of the sous vide stick.
2. Fill the bottles with the chemistry for your process, each with the amount your tank needs for rotary processing.
3. Plug in the power supply and switch on the **pump** with its button. It stays on for the whole session and keeps the water moving
   around the bottles.
4. Set the process temperature on the sous vide stick and switch it on. With the 1100 W stick the bath and the full bottles are ready
   in about 15 minutes.
5. Meanwhile load the film onto the reels and into the tank in the dark, and close the tank.
6. Press **CW** on the controller. From now on the star keeps turning, back and forth, until the end of the session.

**Check:** the sous vide stick shows the process temperature, the water flows around the bottles, and the star turns.

## 6.3 Develop { #develop }

!!! tip "The motor never stops"
    Leave the motor running for the whole session: you take the tank off and lay it back while the star turns. When the socket
    meets the star, the motor may slip a few steps and click until the two catch each other. This is intended: the low current of the
    motor and the slowest start and stop of [6.1](#controller) make it slip instead of pushing. Do not press RUN/STOP between the steps.

Each step of your process is the same:

1. **Pour in.** Stand the tank upright, open its lid and pour in the bottle of the next step. Close the lid.
2. **Lay the tank on the rollers**, socket towards the turning star, and push it gently against the star until they catch. Start your
   timer. Hold the tank by its upper part: only its underside is in the water, so your hands stay out of it.
3. **Pour out.** At the end of the step lift the tank off the rollers, stand it upright, open the lid and pour the chemistry back
   into its bottle or into the waste, as your chemistry says.
4. Go on with the next step.

Something fell into the water, or you have to reach into it? Unplug the sous vide stick first.

Times, temperatures, pre-wash and rinses come from the instructions of your chemistry. Treat the pouring time as part of each step,
as the instructions do for rotary processing.

## 6.4 After the session { #after }

1. Lift off the tank, press **RUN/STOP** on the controller, switch off the sous vide stick and the pump, and unplug both the
   stick and the power supply before you reach into the water.
2. Rinse the tank, its lid and the reels, and leave them to dry.
3. Lift off the rods with the tank, put everything into the bath, close its lid and put the machine away.

**Happy developing!**
