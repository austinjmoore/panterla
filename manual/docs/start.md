# Before you start

Read this page once before you order anything. It says which tools you need, what you should be able to do and how to plan the
time, so that nothing surprises you halfway through the build.

## What you need besides the parts

The [Parts](bom.md) list holds everything that goes into the machine, and also the hex keys, the heat-set inserts and the epoxy.
You also need:

- **A 3D printer** that prints PETG, ABS and TPU 95A. All parts were printed on a Bambu Lab A1 with a 0.4 mm nozzle; see
  [3D printing](printing.md).
- **A film developing tank and reels** of the JOBO 1500 series (they are on the [Parts](bom.md) list) and the chemistry for your
  process.

## Tools

| Tool | Used in |
| --- | --- |
| Drill with a 5 mm bit (a 2 mm and a 3 mm bit help to clean printed holes) | [1.6](steps/frame.md#drill), [2.3](steps/rollers.md#brackets), [3.3](steps/drive-box.md#wall) |
| Jigsaw or rotary tool, and a file | [3.3](steps/drive-box.md#wall), the opening in the bath wall |
| Soldering iron with a conical tip, about 240 °C | [3.2](steps/drive-box.md#inserts), heat-set inserts only |
| Turbo (jet flame) lighter and a flat metal object, such as the side of a spanner | [1.4](steps/frame.md#join), filament rivets |
| Flush cutters | [1.4](steps/frame.md#join) |
| Wire stripper | [3.7](steps/drive-box.md#power), [3.8](steps/drive-box.md#fan), [3.9](steps/drive-box.md#controller) |
| Crimp pliers for wire end ferrules, 0.75 mm² | [3.8](steps/drive-box.md#fan), [3.9](steps/drive-box.md#controller) |
| Hex key 2.5 mm, 7 mm spanner | most steps |
| Ruler, set square, marker, tape | [1.5](steps/frame.md#mark), [2.3](steps/rollers.md#brackets), [3.3](steps/drive-box.md#wall), [3.4](steps/drive-box.md#leg) |
| Fine sandpaper | [3.4](steps/drive-box.md#leg) |
| Disposable gloves | [3.4](steps/drive-box.md#leg), epoxy |
| Safety glasses | drilling and cutting |
| Small screwdriver | [3.9](steps/drive-box.md#current), the current screw of the controller |
| Multimeter (optional) | [3.9](steps/drive-box.md#current), the motor current; [3.10](steps/drive-box.md#test), a short circuit check before the first power-on |

## What you should be able to do

You do not need electronics skills. If you can do the following, you can build PanterLA:

- **Print** PETG, ABS and TPU and take the parts off the bed cleanly.
- **Drill and cut plastic:** about a dozen 5 mm holes and one rectangular opening in the wall of the bath.
- **Set heat-set inserts** with a soldering iron. If you have never done it, practise on a spare print first.
- **Strip wires and crimp ferrules.** There is no soldering of wires: they go into lever connectors and screw terminals.

The sous vide stick plugs into the mains on its own. Everything you wire yourself runs on 24 V from a ready-made power supply.

## How to plan the time

1. **Order the parts first.** Some come from far away and take a while. Print while you wait.
2. **Print:** about **38 hours** of printer time for one machine, or about 33 hours with the [ready sets](printing.md), spread
   over several days. Each chapter also says what to print for it, so you can start building while the rest prints.
3. **Build** the chapters in order. Plan one wait: the epoxy of the pump leg ([3.4](steps/drive-box.md#leg)) needs to harden, best overnight.

How long the build itself takes will be added here once it has been timed on a real build.

## If you get stuck

Look into [7. If something does not work](steps/trouble.md) first. Still stuck?
[Open an issue on GitHub](https://github.com/sasha-nordiclab/panterla/issues): say which step and add a photo if you can.

## Safety

- Wear **safety glasses** when you drill and cut.
- The soldering iron, the inserts and the lighter flame **burn**. Work with fresh air when you set inserts and print ABS.
- Wear **gloves** for the epoxy and later for the chemistry.
- The machine stands in water next to a mains device. Read the safety notes in [6. Using it](steps/use.md) before the first
  session.
