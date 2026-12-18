# Dining Inlay

**Built** · Workshop · Revision 1

Anchor at the center section of the five-block dining table, at tabletop block height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The braid marks the four corners and each side midpoint around the six chairs. The seven blue lamps sit directly under the timber posts and echo the [east balcony](../east-balcony/).
Use the same table anchor as [Dining Lanterns](../dining-lanterns/). Keep a one-block gap between the long table and the serving table.
All five inward-facing torches were recovered. The [lighting survey](lighting.json) covers 107 walking positions. Block light after installation ranged from 9 to 14.

## Construction order

1. **paving** (20) Chisel the perimeter in place. Cut all twenty Big Tiles to Arrayed Bricks. Recut the four corners and four midpoints to Braid.
2. **lamps** (7) Replace one pedestal at a time with a Workshop Lamp. Check the light under each timber before continuing. Keep the stone lip around the tipi closed.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 12 |
| B | `chisel:cobblestone` | 5 | variation=5 | 8 |
| E | `minecraft:torch` | 1 | facing=east | 0 |
| N | `minecraft:torch` | 4 | facing=north | 0 |
| S | `minecraft:torch` | 3 | facing=south | 0 |
| W | `divinerpg:workshop_lamp` | 0 |  | 7 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -4, 2, 0 | E | Recover after all seven lamps are lit. |
| 0, 2, -3 | S | Recover after all seven lamps are lit. |
| 0, 2, 3 | N | Recover after all seven lamps are lit. |
| 5, 2, -3 | S | Recover after all seven lamps are lit. |
| 5, 2, 3 | N | Recover after all seven lamps are lit. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
