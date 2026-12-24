# Copper quay

**In service.** The first loaded run stopped automatically after 44.09 seconds. Copper reached the shared drawer and a subsequent iron run used the same outlet successfully. Leave the manual stop engaged between orders.

[Deck structure](copper-deck.nbt) · [Floor, controls and wiring](copper.json) · [Drive layers](drive-pair.svg) · [Ore survey](cores.json)

![Copper deck with granite inlay and a separate detail of the landing](copper.svg)

## Find the site

From the Magnetite wheel go 21 blocks east, keeping the same height and north–south position. Cinnabar is another 16 blocks east. Count all offsets in this plan from the Copper wheel center. The floor is four below that center. The structure starts at **[−3, −4, −5]** and includes the raised operator platform. Keep the existing three-wide walk along the north edge.

The 88 floor blocks use 46 Chisel Andesite, 22 Underground Biomes Black Granite, 11 Chisel Granite and nine Neon lamps. The landing adds five Black Granite blocks, three matching stairs and a tenth lamp. Walk south up the middle stair to stand on the light at **[5, −2, −4]**. The orange inlay identifies copper from either end of the walk.

## Drive and control panel

The assembled drive has 39 excavator blocks and 29 wheel blocks. All 12 temporary supports are clear. With the motor disconnected, the control changed from 0 to 15 and the latch reset from 144 to 96. The reset was observed 43.55 seconds after the button test began. The manual stop is engaged.

## Assembly reference

Use the 68 permanent cells and 12 temporary supports in the [north-facing drive](drive-pair.json). Apply its local offsets once at Copper. Fit the ends of each row first and work toward its center so the finished blocks leave a clear angle to the remaining faces. Keep the north face of the hammer target clear until the wheel forms.

## Ore return

The birch drawer at Copper and the spruce drawer at Magnetite share one extract-only ME storage bus. It reads the spruce drawer from below. All eight channels on the west outlet are in use. Keep the three-wide service aisle clear and the drawer fronts accessible.

Run **22 Ender IO item conduits** in one straight line above the walk. Follow the green channel from the birch drawer west to the spruce drawer. Both ends connect down to the top of a drawer. The twenty intermediate segments have no external ports.

| Position from Copper | Conduit setting |
| --- | --- |
| −21, 1, −5 | Insert only into the spruce drawer. Set this end first. |
| 0, 1, −5 | Extract from the birch drawer. Fit a Basic Item Filter before setting redstone to Always Active. |

Allow copper ore, vanilla gold ore and nickel ore. Enable metadata matching and leave ore dictionary matching off. The two north-facing drawers each have a tier I storage upgrade. Keep all compartments locked, with room for 1,024 items apiece and no void upgrade.

| Face viewed from the north | Copper | Magnetite |
| --- | --- | --- |
| Upper left | Copper | Iron |
| Lower left | Gold | Gold |
| Upper right | Nickel | Copper |
| Lower right | Locked empty | Nickel |

**Transfer test.** During a short wheel run the birch drawer filled and cleared. The spruce drawer gained four gold ore and two copper ore. Its iron and nickel counts held at one and two. The drive was locked again after the test.

## Running an order

1. Check all other wheels are stopped, the receiving drawer has space, the service deck is clear and the charge signal is at least 12.
2. From the lit landing, release the manual stop and press the button once. The timer runs for 840 ticks. The charge interlock can cut the run short.
3. Watch the wheel come to rest. Reapply the manual stop before leaving the landing. Allow time for items in transit to arrive. An empty source drawer alone does not confirm delivery.

The insulated feed runs from the relay four west and eighteen north, one above center. Keep the charge wire on the separate span shown in the plan.
