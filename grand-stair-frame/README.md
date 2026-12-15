# Grand Stair Frame

**Built** · House lead · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The two window frames echo the [forge](../forge-front/) across the aisle. The blue glass is existing work.
Both lanes passed a two-way walk test. Keep the landing open on the lower floor.

## Construction order

1. **retain** (8) Keep the blue side windows and the two pairs of blue transoms in place.
2. **lamps** (2) Chisel the two north lights in place to match the forge.
3. **base** (6) Lay three dark panels under each side window.
4. **posts** (10) Face the returns with bronze and silver. Vent panels face the upper landing.
5. **band** (4) Set blue panels over the sides and the south entrance. Fit the west one from the stair below the forge pendant.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:andesite` | 7 | variation=7 | 0 |
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| G | `minecraft:stained_glass` | 11 | color=blue | 8 |
| H | `minecraft:glowstone` | 0 |  | 0 |
| I | `chisel:diorite` | 7 | variation=7 | 0 |
| J | `chisel:factory` | 13 | variation=13 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `chisel:marble2` | 7 | variation=7 | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |
| V | `chisel:factory` | 15 | variation=15 | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 4, -1, -1 | H | Carve the lattice in place. |
| 7, -1, -1 | H | Carve the lattice in place. |
| 4, 1, -1 | A | Swap the stone for the specified panel. |
| 4, 0, -1 | M | Swap the stone for the specified panel. |
| 4, -2, -1 | M | Swap the stone for the specified panel. |
| 4, 1, 1 | A | Swap the stone for the specified panel. |
| 4, 0, 1 | I | Swap the stone for the specified panel. |
| 4, -1, 1 | A | Swap the stone for the specified panel. |
| 4, -2, 1 | M | Swap the stone for the specified panel. |
| 4, -2, 0 | T | Swap the stone for the specified panel. |
| 4, 1, 0 | I | Swap the stone for the specified panel. |
| 7, 1, -1 | A | Swap the stone for the specified panel. |
| 7, 0, -1 | M | Swap the stone for the specified panel. |
| 7, -2, -1 | M | Swap the stone for the specified panel. |
| 7, 1, 1 | A | Swap the stone for the specified panel. |
| 7, 0, 1 | I | Swap the stone for the specified panel. |
| 7, -1, 1 | A | Swap the stone for the specified panel. |
| 7, -2, 1 | M | Swap the stone for the specified panel. |
| 7, -2, 0 | T | Swap the stone for the specified panel. |
| 7, 1, 0 | I | Swap the stone for the specified panel. |
| 5, 1, 2 | A | Swap the stone for the specified panel. |
| 6, 1, 2 | A | Swap the stone for the specified panel. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
