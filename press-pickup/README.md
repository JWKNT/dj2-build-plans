# Press Pickup

**Built** · House lead · Revision 1

Anchor at the chest beside the furnace stair. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face north from the aisle. Leave both through lanes and the view above the grille clear. The cabinet holds finished press orders.
Write these four lines on the sign, top to bottom.
- `PRESS PICKUP`
- `-------------`
- `Finished parts`
- `Plates + rods`

## Construction order

1. **back** (1) Seat the blue backplate on the existing sill.
2. **cabinet** (1) Stand south of the cabinet. Place the chest with its latch toward the aisle.
3. **frame** (7) Raise two metal jambs and join the brass corners with the grille.
4. **label** (1) Mount the pickup sign flat against the backplate and verify chest access.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 1 |
| C | `minecraft:chest` | 3 | facing=south | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| F | `chisel:factory` | 14 | variation=14 | 2 |
| J | `chisel:factory` | 13 | variation=13 | 1 |
| V | `chisel:factory` | 15 | variation=15 | 2 |
| Y | `minecraft:wall_sign` | 3 | facing=south | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
