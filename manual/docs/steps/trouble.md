# 7. If something does not work

Find what you see in the tables and try the causes from top to bottom.

!!! danger "Unplug first"
    Unplug the power supply before you touch a wire, and the sous vide stick before you put your hands into the water. Never connect or
    disconnect the motor while the controller has power: this can destroy the controller.

## 7.1 No power { #power }

| What you see | Cause | What to do |
| --- | --- | --- |
| Display dark, fan stands still | The plug is not in completely, or the socket has no power | Push the plug in up to the stop, try another socket |
| | A wire is loose in a lever connector | Pull each wire lightly; strip it to 11 mm and put it in again ([3.7](drive-box.md#power)) |
| | Plus and minus are swapped | Compare with the [wiring diagram](drive-box.md#test) |
| Display on, fan stands still | A fan wire slipped out of its ferrule, or the two fan wires are swapped | Check both twin ferrules ([3.8](drive-box.md#fan)): yellow to VIN, black to GND |
| | A wire touches the blades | Move the wire away |
| Something is hot or smells | Wrong connection or bare copper | Unplug at once and compare every row of the table in [3.10](drive-box.md#test) |

## 7.2 The motor { #motor }

| What you see | Cause | What to do |
| --- | --- | --- |
| **CW** and **CCW** do nothing, the motor turns only when you turn the knob | The controller still has its factory mode `P01` | Set `F-01` to `P06` and the other values of [6.1](use.md#controller) |
| It turns forward and back once and stops | `F-06` has its factory value `1` | Set `F-06` to `----`, or to `9999` |
| It hums or shakes and does not turn | A motor wire is loose, or the pairs are mixed | Black and blue belong to A+ and A-, green and red to B+ and B- ([3.9](drive-box.md#controller)) |
| It does not make 2 full turns each way, or makes more | The switches and `F-09` do not match | Switches OFF, ON, OFF; `F-09` = `160`, `F-02` and `F-04` = `3200` |
| It knocks at every change of direction | Start and stop are too hard | Set `F-12` to `001` |
| The speed is suddenly different | Somebody turned the knob while the motor was running | Set `F-03` and `F-05` to `75.0` again |
| It is too hot to touch | It runs at its rated current, or above it | A hot motor is normal. If the printed box becomes soft, stop, check that the fan runs and that the current is not above 1.2 A ([Motor current](drive-box.md#current)), and turn it down if needed |

It does not matter which way the motor turns first: it goes both ways.

## 7.3 The tank { #tank }

A few clicks when you lay the tank on the turning star are intended. They stop as soon as the star and the socket catch.

| What you see | Cause | What to do |
| --- | --- | --- |
| It clicks on and on, the tank does not turn | The tank is not pushed against the star | Push it gently towards the star until they catch |
| | The tank rubs on something or lies unevenly | Unplug, turn the tank by hand and set the tyres again ([2.5](rollers.md#tank)) |
| | The current is set too low | Set the current screw to 1.2 A, not higher ([Motor current](drive-box.md#current)) |
| The star turns, but the socket slips on the tank | The socket does not sit completely on its four pegs | Dry the end of the tank and press the socket onto the pegs again ([3.3](drive-box.md#wall)) |
| The motor turns, the star does not | The flat sides of star and shaft do not match | Put the star on again ([3.15](drive-box.md#star)) |
| The tank wanders along the rods | No tyre stops at the raised ring | Set one tyre on each rod against the ring ([2.5](rollers.md#tank)) |

## 7.4 The pump { #pump }

| What you see | Cause | What to do |
| --- | --- | --- |
| It does not start | The button is not pressed in: it stays down when it is on | Press it once more |
| | A wire is loose at the button or at the pump connector | Check the two connectors with pump wires ([3.7](drive-box.md#power)) |
| | Plus and minus of the pump are swapped | Correct the wires. The wrong polarity can damage the pump: if it still does not start, it has to be replaced |
| It runs, but the water does not move | It sucks air: the pump does not prime itself | Switch it off and fill the bath up to the [right level](use.md#ready), so that the pump is completely under water |
| | Dirt in the inlet | Unplug, rinse the inlet with clean water |
| It is loud | Air in the pump | Switch it off for a few seconds, let the air rise and switch it on again |

## 7.5 Water and heat { #water }

| What you see | Cause | What to do |
| --- | --- | --- |
| The sous vide stick does not start or reports an error | The water is below its **MIN** mark | Fill up to the [right level](use.md#ready), then look into the manual of the stick |
| The water is near the motor shaft | Too much water, or the tank raised the level | Unplug everything and take water out until it is below the soft ring behind the star |
| Water inside the drive box | It came in along the shaft or under a lid | Unplug everything, open the lids and let it dry completely. Check the gaskets, then repeat the [test](drive-box.md#test) before you close it |
| Water drips outside the bath | The water stands too high and reaches a hole in the bath wall | Unplug everything, take water out down to the [right level](use.md#ready) and dry the wall. If it still drips, find the hole and tighten its screw |

## Still stuck? { #ask }

[Open an issue on GitHub](https://github.com/sasha-nordiclab/panterla/issues). Say what you see, which step you are at and what you
have tried. A photo of the wires and one of the controller display help most.
