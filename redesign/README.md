# PanterLA redesign (work in progress)

A modified version of [PanterLA](https://github.com/sasha-nordiclab/panterla) by sasha-nordiclab, under the same
[CC BY-NC-SA 4.0](../LICENSE) licence. Nothing in this folder has been built yet. The original manual and print files are unchanged.

| Folder | What | State |
| --- | --- | --- |
| [magnetic-drive](magnetic-drive/README.md) | Bench test for turning the tank through a solid wall | Ready to print |
| [control-board](control-board/README.md) | Specification for a board that replaces the ZK-SMC02 | Draft, no schematic yet |

## Order of work

1. Print the magnetic drive test and measure when it slips.
2. Use that result to set the wall thickness and motor position, then model the new drive box.
3. Fix the board outline and connector positions to suit the box, then draw the schematic and layout.
4. Write and test the firmware.

The stepper gives way to a brushless geared motor; see the [board specification](control-board/README.md#motor).

The smaller changes from the review (drill templates, screws in place of rivets and epoxy) go in with step 2,
because they touch the same parts. Whether the pump stays depends on a water test with the sous vide stick alone.

## Roller bearings

The steel rods now turn directly in PETG slots, under water. The new brackets will take four plastic sleeve bearings, 10 mm bore and
about 12 mm outside, that stay on the rod ends and drop into the slots with them.

- **Material:** igus [iglide H370](https://www.igus.com/info/iglide-material-h370), made for underwater use: friction on steel 0.04 in water
  under ideal conditions, 0.07 to 0.17 dry. Confirm that the 10 mm size can be bought singly.
- **Expected gain:** rod drag at the tank falls from an estimated 7 Ncm to about 1 to 3 Ncm.
- **Not sealed steel ball bearings:** their seals slow water down but do not keep it out, and common 440 stainless
  [corrodes when submerged](https://www.smbbearings.com/are-corrosion-resistant-bearings-waterproof).
- **Bracket change:** the arm needs to be slightly thicker around each slot. A 19 mm ball bearing would need a much larger bracket.
