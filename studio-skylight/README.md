# Studio Skylight

**Built** · House lead · Revision 3

Anchor at the center of the five by five opening over the former casting bay, six blocks above the center seared floor tile. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Cross the workshop skylight at floor level from any of the four sides. The stone ends mark the blue corners. The middle three lanes stay clear through each entrance.
The sixteen glass blocks and nine metal tiles remain in place. The survey of the glazing, entrances and approaches covered 49 walking tiles with block light from 9 to 13.

## Construction order

1. **rim** (16) Place the four blue circuit corners and a metal column at the midpoint of each edge. Fit steel-framed glass into each remaining gap.
2. **center** (9) Join the four sides with a three by three square of steel-framed glass around a single metal column. Check all 25 positions from above and below.
3. **corners** (8) Keep two short stone ends at each corner. Open the central three blocks on every side. Keep the paving under the old curb.
4. **lighting** (2) Keep two upright torches on the south ends, in line with the blue corners.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:factory1` | 0 | variation=0 | 4 |
| C | `chisel:factory` | 15 | variation=15 | 5 |
| G | `chisel:glass` | 9 | variation=9 | 16 |
| R | `minecraft:torch` | 5 | facing=up | 2 |
| S | `chisel:cobblestone` | 7 | variation=7 | 8 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -3, 1, -1 | S | Recover this curb tile after checking the floor below it. |
| -3, 1, 0 | S | Recover this curb tile after checking the floor below it. |
| -3, 1, 1 | S | Recover this curb tile after checking the floor below it. |
| -1, 1, -3 | S | Recover this curb tile after checking the floor below it. |
| -1, 1, 3 | S | Recover this curb tile after checking the floor below it. |
| 0, 1, -3 | S | Recover this curb tile after checking the floor below it. |
| 0, 1, 3 | S | Recover this curb tile after checking the floor below it. |
| 1, 1, -3 | S | Recover this curb tile after checking the floor below it. |
| 1, 1, 3 | S | Recover this curb tile after checking the floor below it. |
| 3, 1, -1 | S | Recover this curb tile after checking the floor below it. |
| 3, 1, 0 | S | Recover this curb tile after checking the floor below it. |
| 3, 1, 1 | S | Recover this curb tile after checking the floor below it. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
