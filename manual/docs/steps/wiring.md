# 5. Wiring overview

You made most of these connections in [chapter 3](drive-box.md#power). Use this table to check them.

All 24 V wiring is inside the motor housing. Wires: 0.75 mm² (18 AWG) black for minus, red for plus; ferrules on every wire that goes into a screw terminal of the controller. WAGO connectors take bare wire: strip 11 mm, no ferrule, no tinning, one wire per opening.

| From | To | How |
| --- | --- | --- |
| Power supply | DC jack in the housing wall | Plug in |
| DC jack plus and minus | Plus and minus WAGO | Red and black wire |
| Plus and minus WAGO | Controller DC+ and DC- | Red and black wire |
| Fan: yellow (+24 V) and black | Controller DC+ and DC-, together with the supply wire | Cut the fan plug off; crimp each fan wire with its supply wire into one twin ferrule. The fan wire is thin: fold its stripped end double first. Blue and green stay unconnected: the fan runs at full speed |
| Plus WAGO | Button, first wire | Button's own wire |
| Button, second wire | Pump plus | 2-way WAGO |
| Pump minus | Minus WAGO | Pump's own wire |
| Motor | Controller A+, A-, B+, B- | The motor's own 1 m cable: black A+, blue A-, green B+, red B-. Ferrules on the bare ends; if the cable ends in a plug, cut it off |
