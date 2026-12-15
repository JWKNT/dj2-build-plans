# Press Floor Lights

**Built** · Workshop · Revision 1

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The crew measured a minimum walking light level of 11. Leave the space under all three outputs open.

## Construction order

1. **lights** (4) Recess both pairs of lattice lamps at the ends of the press aisle. Retain the dark strip between them.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `chisel:factory` | 6 | variation=6 | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| R | `minecraft:torch` | 5 | facing=up | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -11, -1, 8 | C | Fit a flush lamp in the end cap. Keep the other lane intact. |
| -11, -1, 9 | C | Fit a flush lamp in the end cap. Keep the other lane intact. |
| -6, -1, 8 | C | Fit a flush lamp in the end cap. Keep the other lane intact. |
| -6, -1, 9 | C | Fit a flush lamp in the end cap. Keep the other lane intact. |
| -10, 0, 8 | R | Recover this standing torch once both pairs are lit. |
| -7, 0, 8 | R | Recover this standing torch once both pairs are lit. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
