# PanterLA

Open-source machine for developing film at home by rotation: a stepper motor turns a JOBO 1500-series tank in a water bath
that a sous vide stick keeps at process temperature.

<p align="center">
  <img src="manual/docs/images/overview/machine-bottle-side.jpg" width="480" alt="PanterLA: the bath with the tank, the bottles, the heater and the drive box">
</p>

- **Build manual:** https://panterla.nordiclab.org/
- **Questions and problems:** [open an issue](https://github.com/sasha-nordiclab/panterla/issues)
- **Support the project:** [Ko-fi](https://ko-fi.com/nordiclab)

## What it does

A JOBO 1500-series tank lies on two rollers in a water bath and a stepper motor turns it, two turns forward and two back, all
through the session. A sous vide stick holds the bath at process temperature and a 24 V pump circulates the water, so the
temperature is the same everywhere in the bath. Six 600 ml JOBO bottles with the chemistry stand in the same bath and warm up
with it. You pour the chemistry in and out of the tank by hand; the machine keeps the temperature and the agitation constant.

- **Any process:** black and white, C-41, E-6, ECN-2 and any other film process.
- **Any film that fits a JOBO 1500-series tank:** 35 mm, 120 and other formats on JOBO 1500 reels, tanks up to 5 reels long.
- **Paper too:** colour and black and white prints up to A4 in a JOBO 1500-series drum.
- **Fast warm-up:** with an 1100 W sous vide stick the bath and the full bottles reach process temperature in about 15 minutes.

## Why

We know of no machine on the market that does the same job at this price. The rotary processors that exist fall far behind in
temperature stability. PanterLA does one thing, develops film at home in the best quality you can reach for as little money as
possible, and it will not grow extra features.

- **Standard parts.** Everything is bought off the shelf or printed: a plastic storage box, a sous vide stick, a small pump, a
  NEMA 17 stepper motor with a ready-made controller, steel rods and screws. Every part can be repaired or replaced.
- **Simple build.** No electronics skills and no soldering of wires: the wires go into lever connectors and screw terminals
  with ferrules. Everything you wire yourself runs on 24 V from a ready-made power supply.
- **Prints on a basic printer.** All parts were printed and tested on a Bambu Lab A1.
- **Everything in one box.** After developing, lift off the rods with the tank, put everything into the bath, close its lid and
  put it away. Good for homes with children or pets and for anyone without a fixed darkroom table.
- **Two machines, no waiting.** It is small enough to build two: while one warms fresh chemistry, you develop in the other.
- **No lift, on purpose.** A lift would almost double the cost of the parts and would not make the development better. You
  pour by hand and wear gloves either way.

## How it is built

<p align="center">
  <img src="manual/docs/images/overview/machine-tank-side.jpg" width="49%" alt="The machine from the tank side">
  <img src="manual/docs/images/overview/drive-box-front.jpg" width="49%" alt="The drive box">
</p>

- **Bath:** a 15 l plastic box with a lid, 400 x 300 mm, holds the water, the sous vide stick and the pump.
- **Bottle frame:** printed frames, riveted together with filament and screwed to the bath wall, hold the six bottles and the
  heater.
- **Rollers:** two Ø10 mm stainless rods with printed TPU tyres in printed brackets carry the tank and let it turn.
- **Drive box:** hangs on the bath wall and holds the motor, the ZK-SMC02 stepper controller, the fan, the pump button and the
  power jack. A printed star coupling turns the tank; you take the tank off and lay it back while the star keeps turning.

## What it takes

| | |
| --- | --- |
| Parts and filament | about €583, or about €423 if you already have a JOBO tank and reels (December 2026, without shipping) |
| 3D printing | 37 pieces in PETG, ABS and TPU 95A, about 38 hours of printer time, ready print sets per filament |
| Tools | drill, jigsaw or rotary tool, soldering iron for heat-set inserts, wire stripper, crimp pliers, hex key |
| Skills | printing, drilling and cutting plastic, setting heat-set inserts, crimping ferrules |

The manual lists every part with a link to a shop, every printed part with its file, and every step with pictures:
[Parts](https://panterla.nordiclab.org/bom/), [3D printing](https://panterla.nordiclab.org/printing/),
[Before you start](https://panterla.nordiclab.org/start/), [Assembly](https://panterla.nordiclab.org/steps/).

## Support the project

PanterLA exists only thanks to the NordicLab community and its patrons. Their donations let me work on this project, live
the way I do and make open projects independently, with no company or investor behind them. If you like this philosophy,
[become a monthly member or make a one-time donation on Ko-fi](https://ko-fi.com/nordiclab).

## Status

Work in progress. The author has built the machine and develops film with it; it now needs builds by other people to
confirm it. If you build one, please tell us how it went in an [issue](https://github.com/sasha-nordiclab/panterla/issues).
The manual is still being written: steps marked *draft* are written from the CAD model and have not yet been followed step
by step on a real build. What changed between versions, and what to print again
after a change, is in [Revisions](https://panterla.nordiclab.org/revisions/).

## This repository

| Path | What |
| --- | --- |
| `manual/docs/` | the build manual (MkDocs), published at https://panterla.nordiclab.org/ |
| `manual/docs/bom.md` | parts list |
| `manual/docs/printing.md` | print settings and the list of printed parts |
| `manual/docs/print/` | print files (STEP), one per part |
| `manual/docs/bundles/` | ready print sets (3MF), one per filament |

This repository is generated from the private development repository; changes made here directly are overwritten. Found a
mistake or have an idea? [Open an issue](https://github.com/sasha-nordiclab/panterla/issues).

## License

Copyright 2026 sasha-nordiclab. Everything in this repository (design files, 3D models, manual, pictures) is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), full text in `LICENSE`.

- **Allowed:** build a machine for yourself, change the design, share your changes under the same license with credit to the author.
- **Not allowed without permission:** selling machines, kits, printed parts or the files, or any other commercial use.
  Only the author builds and sells PanterLA. For a commercial license, open an issue or contact
  [sasha-nordiclab](https://github.com/sasha-nordiclab) on GitHub.
- The name PanterLA is not covered by this license.
- Product photos of bought parts (`manual/docs/images/parts/*-photo.jpg`) belong to their shops and makers and are not covered by this license.
