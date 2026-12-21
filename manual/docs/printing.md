# 3D printing

All printed parts of one machine: **37 pieces, about 38 hours** of printer time, everything with **100 % infill**. All of them were printed on a
Bambu Lab A1 with a 0.4 mm nozzle; almost any other printer that takes PETG, ABS and TPU will do. The largest part is 180 x 73 x 66 mm.

## Ready sets, one per filament

Each set holds every part of one filament, already in the right quantity: about 33 hours in all on a Bambu Lab A1.

| Filament | Download | Pieces | Plates, 256 x 256 mm | Time |
| --- | --- | ---: | ---: | ---: |
| PETG | **[PanterLA-PETG.3mf](bundles/PanterLA-PETG.3mf)** | 15 | 3 | 21 h 17 min |
| ABS | **[PanterLA-ABS.3mf](bundles/PanterLA-ABS.3mf)** | 2 | 1 | 1 h 07 min |
| TPU 95A | **[PanterLA-TPU-95A.3mf](bundles/PanterLA-TPU-95A.3mf)** | 20 | 1 | 10 h 09 min |

1. Drag the file into your slicer. The parts come in as separate objects. If the slicer says that the file is not its own
   project, load the geometry only.
2. Press **Arrange**: the slicer spreads the parts over as many plates as it needs. **Leave auto-orient off:**
   every part already lies the way it was designed to print.
3. Choose the filament and the settings from the table below: the sets hold only the parts, no printer settings.

Every part as its own STEP file: [all print files (ZIP)](PanterLA-print-files.zip), or one by one under [Files](#files).

## How to print

- **Do not turn the parts.** Every file already lies the right way: the bottom of the model goes on the bed.
- **100 % infill.** Print every part solid, in all three materials.
- **No supports, no brim.** The parts are designed to print without supports.
- **Pieces:** print as many of each file as the "Pieces" column says.
- **Colour:** one colour is enough. Try your colours on the [Colours](colours.md) page first.
- **Lid screw holes:** a 0.2 mm skin closes the screw holes of the motor lid and the controller lid, so that they print without
  supports. Push the screw through it or open it with a 3 mm drill.

| Setting | PETG | ABS | TPU 95A |
| --- | ---: | ---: | ---: |
| Layer height | 0.2 mm | 0.2 mm | 0.2 mm |
| Line width | 0.6 mm | 0.6 mm | 0.6 mm |
| Walls | 3 | 3 | 3 |
| Top and bottom layers | 5 | 5 | 5 |
| **Infill, rectilinear** | **100 %** | **100 %** | **100 %** |
| Nozzle temperature | 255 °C | 245 °C | 230 °C |
| Bed temperature, textured PEI | 80 °C | 100 °C | 60 °C |

The temperatures suit AzureFilm filaments (PETG HF, ABS Plus, TPU); for another brand use the values on its spool.

## Files

Times are OrcaSlicer estimates for the Bambu Lab A1 with the settings above, one piece per plate; small pieces printed together
take less. The mass is for all pieces, printed solid.

### PETG: about 24 hours, 705 g

| Picture | Part | File | Pieces | Time, each | Mass, g |
| --- | --- | --- | ---: | ---: | ---: |
| <img src="../images/print/BottleFrame-LeftBody.png" width="110" alt="Bottle frame, left end"> | Bottle frame, left end | [BottleFrame-LeftBody.step](print/BottleFrame-LeftBody.step) | 1 | 2 h 46 min | 88.5 |
| <img src="../images/print/BottleFrame-Body.png" width="110" alt="Bottle frame, middle module"> | Bottle frame, middle module | [BottleFrame-Body.step](print/BottleFrame-Body.step) | 2 | 2 h 54 min | 181.4 |
| <img src="../images/print/BottleFrame-HeaterBody.png" width="110" alt="Heater frame, right end"> | Heater frame, right end | [BottleFrame-HeaterBody.step](print/BottleFrame-HeaterBody.step) | 1 | 2 h 28 min | 85.5 |
| <img src="../images/print/StorageBox-LeftClampSpacer.png" width="110" alt="End spacer, left end of the bottle frame"> | End spacer, left end of the bottle frame | [StorageBox-LeftClampSpacer.step](print/StorageBox-LeftClampSpacer.step) | 1 | 8 min | 0.3 |
| <img src="../images/print/MotorHousing-Box.png" width="110" alt="Drive box"> | Drive box | [MotorHousing-Box.step](print/MotorHousing-Box.step) | 1 | 5 h 41 min | 173.3 |
| <img src="../images/print/MotorHousing-MotorLid.png" width="110" alt="Motor lid"> | Motor lid | [MotorHousing-MotorLid.step](print/MotorHousing-MotorLid.step) | 1 | 54 min | 23.6 |
| <img src="../images/print/MotorHousing-ControllerLidStock.png" width="110" alt="Controller lid"> | Controller lid | [MotorHousing-ControllerLidStock.step](print/MotorHousing-ControllerLidStock.step) | 1 | 39 min | 14.8 |
| <img src="../images/print/MotorHousing-CtlCoverStock.png" width="110" alt="Hinged controller cover"> | Hinged controller cover | [MotorHousing-CtlCoverStock.step](print/MotorHousing-CtlCoverStock.step) | 1 | 1 h 02 min | 23.3 |
| <img src="../images/print/MotorHousing-MountWedge.png" width="110" alt="Wedge between the drive box and the bath wall"> | Wedge between the drive box and the bath wall | [MotorHousing-MountWedge.step](print/MotorHousing-MountWedge.step) | 1 | 11 min | 1.8 |
| <img src="../images/print/MotorHousing-JackSpacer.png" width="110" alt="Spacer for the DC jack"> | Spacer for the DC jack | [MotorHousing-JackSpacer.step](print/MotorHousing-JackSpacer.step) | 1 | 8 min | 0.2 |
| <img src="../images/print/MotorHousing-ButtonSpacer.png" width="110" alt="Spacer for the pump button"> | Spacer for the pump button | [MotorHousing-ButtonSpacer.step](print/MotorHousing-ButtonSpacer.step) | 1 | 10 min | 0.6 |
| <img src="../images/print/PumpHolder-Hanger.png" width="110" alt="Pump hanger, glued under the drive box"> | Pump hanger, glued under the drive box | [PumpHolder-Hanger.step](print/PumpHolder-Hanger.step) | 1 | 1 h 20 min | 32.2 |
| <img src="../images/print/RodSupport-Bracket10HeaterEnd.png" width="110" alt="Bracket for the Ø10 mm rods, heater end"> | Bracket for the Ø10 mm rods, heater end | [RodSupport-Bracket10HeaterEnd.step](print/RodSupport-Bracket10HeaterEnd.step) | 1 | 1 h 17 min | 39.9 |
| <img src="../images/print/RodSupport-Bracket10FarEnd.png" width="110" alt="Bracket for the Ø10 mm rods, far end (mirror image)"> | Bracket for the Ø10 mm rods, far end (mirror image) | [RodSupport-Bracket10FarEnd.step](print/RodSupport-Bracket10FarEnd.step) | 1 | 1 h 17 min | 39.9 |

### ABS: about 1 hour, 12 g

ABS is the better choice for these two parts. PETG works too if you do not want to buy a spool of ABS for 12 g, but it is not
recommended.

| Picture | Part | File | Pieces | Time, each | Mass, g |
| --- | --- | --- | ---: | ---: | ---: |
| <img src="../images/print/DrumAdapter-Star.png" width="110" alt="Drive star on the motor shaft"> | Drive star on the motor shaft | [DrumAdapter-Star.step](print/DrumAdapter-Star.step) | 1 | 48 min | 8.4 |
| <img src="../images/print/MotorHousing-MotorSpacer.png" width="110" alt="Spacer in front of the motor"> | Spacer in front of the motor | [MotorHousing-MotorSpacer.step](print/MotorHousing-MotorSpacer.step) | 1 | 18 min | 3.3 |

### TPU 95A: about 13 hours, 102 g

| Picture | Part | File | Pieces | Time, each | Mass, g |
| --- | --- | --- | ---: | ---: | ---: |
| <img src="../images/print/MotorHousing-MotorLidGasket.png" width="110" alt="Gasket of the motor lid"> | Gasket of the motor lid | [MotorHousing-MotorLidGasket.step](print/MotorHousing-MotorLidGasket.step) | 1 | 22 min | 2.3 |
| <img src="../images/print/MotorHousing-CtlLidGasket.png" width="110" alt="Gasket of the controller lid"> | Gasket of the controller lid | [MotorHousing-CtlLidGasket.step](print/MotorHousing-CtlLidGasket.step) | 1 | 24 min | 2.6 |
| <img src="../images/print/MotorHousing-ZkGasket.png" width="110" alt="Gasket of the controller"> | Gasket of the controller | [MotorHousing-ZkGasket.step](print/MotorHousing-ZkGasket.step) | 1 | 10 min | 0.4 |
| <img src="../images/print/ScrewPlug-FlushPlug.png" width="110" alt="Plug over a lid screw"> | Plug over a lid screw | [ScrewPlug-FlushPlug.step](print/ScrewPlug-FlushPlug.step) | 6 | 9 min | 0.6 |
| <img src="../images/print/DrumAdapter-StarGuard.png" width="110" alt="Splash guard behind the star"> | Splash guard behind the star | [DrumAdapter-StarGuard.step](print/DrumAdapter-StarGuard.step) | 1 | 28 min | 3.6 |
| <img src="../images/print/DrumAdapter-StarSocket.png" width="110" alt="Star socket on the tank"> | Star socket on the tank | [DrumAdapter-StarSocket.step](print/DrumAdapter-StarSocket.step) | 1 | 2 h 08 min | 21.6 |
| <img src="../images/print/PumpHolder-Holder.png" width="110" alt="Pump holder"> | Pump holder | [PumpHolder-Holder.step](print/PumpHolder-Holder.step) | 1 | 1 h 29 min | 15.7 |
| <img src="../images/print/RodSupport-Tyre10.png" width="110" alt="Tyre on the rods"> | Tyre on the rods | [RodSupport-Tyre10.step](print/RodSupport-Tyre10.step) | 8 | 54 min | 54.4 |
