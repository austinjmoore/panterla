# PanterLA redesign (work in progress)

A modified version of [PanterLA](https://github.com/sasha-nordiclab/panterla) by sasha-nordiclab, under the same
[CC BY-NC-SA 4.0](../LICENSE) licence. Nothing in this folder has been built yet. The original manual and print files are unchanged.

| Folder | What | State |
| --- | --- | --- |
| [magnetic-drive](magnetic-drive/README.md) | Bench test for turning the tank through a solid wall | Ready to print |
| [rollers](rollers/README.md) | Pool cleaner bearings with thin TPU tires, in place of the solid printed tyres | Ready to try |
| [control-board](control-board/README.md) | Specification for a board that replaces the ZK-SMC02 | Draft, no schematic yet |

## Order of work

1. Print the magnetic drive test and measure when it slips.
2. Use that result to set the wall thickness and motor position (2.4 mm higher if the new rollers are used), then model the new drive box.
3. Fix the board outline and connector positions to suit the box, then draw the schematic and layout.
4. Write and test the firmware.

The stepper gives way to a brushless geared motor; see the [board specification](control-board/README.md#motor).

The smaller changes from the review (drill templates, screws in place of rivets and epoxy) go in with step 2,
because they touch the same parts. Whether the pump stays depends on a water test with the sous vide stick alone.
