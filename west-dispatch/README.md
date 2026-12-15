# West Dispatch

**In progress** · House lead · Revision 1

Anchor at the chest beside the furnace stair. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

West Dispatch shares its left jamb with Press Pickup. Use the right bay for project handoffs. Keep finished metal orders in the left bay.
Write the following lines on the wall sign.
- `WEST DISPATCH`
- `-------------`
- `Build supplies`
- `Crew pickup`

## Construction order

1. **back** (1) Lift the torch and place the blue panel on its sill. Leave the perimeter sealed.
2. **jamb** (3) Match the existing jambs. Fit a dark Tyrian foot, a Factory panel and a brass corner in place of the granite return.
3. **grille** (1) Span the right bay at the same height as the left grille.
4. **cabinet** (1) Stand in the aisle and face north. Seat the chest against the sill with its latch south.
5. **label** (1) Mount the sign on the blue backing. Check each lid, the drawer faces and the two through lanes.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 1 |
| C | `minecraft:chest` | 3 | facing=south | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 1 |
| F | `chisel:factory` | 14 | variation=14 | 1 |
| J | `chisel:factory` | 13 | variation=13 | 1 |
| N | `chisel:granite` | 7 | variation=7 | 0 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| V | `chisel:factory` | 15 | variation=15 | 1 |
| Y | `minecraft:wall_sign` | 3 | facing=south | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 2, 1, -1 | R | Lift the standing torch after checking the ceiling light. Keep the backing sill. |
| 3, 2, 0 | N | Recover the projecting granite corner and replace it with the matching Factory trim. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
