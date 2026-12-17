# Studio Skylight

**Built** · House lead · Revision 4

Anchor at the center of the five by five opening over the former casting bay, six blocks above the center seared floor tile. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The studio skylight has four level entrances. From the dining room, walk between the blue-green corners to cross the glass. The corner lights sit level with the brickwork.
The change list starts from the original curb. If the four entrances are already open, skip the twelve center cuts. Keep the paving beneath them.
The sixteen glass blocks and nine metal tiles remain in place. The survey of the glazing, entrances and approaches covered 49 walking tiles with block light from 9 to 13.

## Construction order

1. **rim** (16) Place the four blue circuit corners and a metal column at the midpoint of each edge. Fit steel-framed glass into each remaining gap.
2. **center** (9) Join the four sides with a three by three square of steel-framed glass around a single metal column. Check all 25 positions from above and below.
3. **lighting** (4) Place one carved glowstone at each outside corner. Recover the two torches on the south side after the lamps are lit.
4. **corners** (8) Replace the two stone ends that touch each lamp with prismarine bricks. Leave the three tiles in the middle of each side clear.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:factory1` | 0 | variation=0 | 4 |
| C | `chisel:factory` | 15 | variation=15 | 5 |
| G | `chisel:glass` | 9 | variation=9 | 16 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| P | `minecraft:prismarine` | 1 | variant=prismarine_bricks | 8 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| S | `chisel:cobblestone` | 7 | variation=7 | 0 |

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
| -2, 2, 3 | R | Recover the torch once its corner lamp is lit. |
| -3, 1, 2 | S | Replace this short stone end with prismarine brick. |
| -2, 1, 3 | S | Replace this short stone end with prismarine brick. |
| 2, 2, 3 | R | Recover the torch once its corner lamp is lit. |
| 3, 1, 2 | S | Replace this short stone end with prismarine brick. |
| 2, 1, 3 | S | Replace this short stone end with prismarine brick. |
| 3, 1, -2 | S | Replace this short stone end with prismarine brick. |
| 2, 1, -3 | S | Replace this short stone end with prismarine brick. |
| -3, 1, -2 | S | Replace this short stone end with prismarine brick. |
| -2, 1, -3 | S | Replace this short stone end with prismarine brick. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2 · Remove the old torches

![Two torch positions to clear](layer-2.svg)
