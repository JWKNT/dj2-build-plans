# Workshop Aisle

**Built** · House lead · Revision 1

Anchor at the northern flush lamp in the factory strip west of the tool island. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Stand on the center strip while changing the side tiles. The silver and blue edges trade sides at each step.

## Construction order

1. **backing** (2) Finish the two missing blue ceiling panels from the lower gallery. Check both from above.
2. **inlay** (14) Follow the two staggered bands along the existing factory spine. Keep both recessed lamps.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 5 | variation=5 | 0 |
| B | `chisel:tyrian` | 11 | variation=11 | 9 |
| C | `chisel:cobblestone` | 6 | variation=6 | 0 |
| D | `chisel:cobblestone` | 8 | variation=8 | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 7 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 0, 6 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 6 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 3 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 3 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 2 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 2 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 1 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 1 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 0 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 0 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 5 | C | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 5 | D | Lift one tile at a time after fitting the backing. Recover the stone. |
| -1, 0, 4 | A | Lift one tile at a time after fitting the backing. Recover the stone. |
| 1, 0, 4 | A | Lift one tile at a time after fitting the backing. Recover the stone. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
