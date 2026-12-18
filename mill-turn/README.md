# Mill Turn

**Built** · Workshop · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow the [kiln road](../kiln-road/) to the landing between the west window and the blast furnace. Retain the graphite rail end.
Opening the window end of the landing gives two walking lanes under the blue lintel. Return both silver panels to stock. The side facing the furnace retains its guard.
The [eight surveyed positions](path.json) have three blocks of headroom throughout. Block light at foot height ranges from 10 to 12.

## Construction order

1. **turn** (3) Use the existing Arrayed Bricks tile on the northeast corner of the turn. Cut Small Tiles on the northwest and southeast corners, with Arrayed Bricks in the southwest corner.
2. **edge** (1) Seat the dark stone from the post on the oak at the edge of the preheater alcove. The finished floor meets the adjacent stone at the same height.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 1 |
| C | `chisel:cobblestone2` | 0 | variation=0 | 1 |
| S | `chisel:cobblestone` | 8 | variation=8 | 2 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |
| V | `chisel:factory` | 15 | variation=15 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -12, 0, -11 | V | Recover this post section. Retain the blue lintel and the window. |
| -12, -1, -11 | V | Recover this post section. Retain the blue lintel and the window. |
| -12, -2, -11 | C | Recover this post section. Retain the blue lintel and the window. |
| -12, -3, -11 | T | Carve in place with the iron chisel. |
| -12, -3, -10 | T | Carve in place with the iron chisel. |
| -11, -3, -10 | T | Carve in place with the iron chisel. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
