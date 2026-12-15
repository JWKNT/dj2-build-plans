# Press Parquet

**Built** · House lead · Revision 1

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow the [west lamps](../press-lamps/) between the two stairways. The long edges repeat the [crusher walk](../crusher-walk/) pattern.
Use a single-mode iron chisel. Work from the adjacent board to keep the walkway intact.

The oak tile at stair offset `(-4, -1, 9)` supports the MV relay on its north face. Leave it in place when changing finishes. Two insulated spans connect the relay to the post above and the junction below. Check both links after service.

## Construction order

1. **spine** (6) Carve the center lane to Planked between the four lamps.
2. **panels** (4) Set a Nailed Panel opposite each lantern. Align all four with the same walking lane.
3. **edges** (14) Frame the open section with two strips of Fancy oak. Stop where the press floor markings begin.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| F | `chisel:planks-oak` | 2 | variation=2 | 14 |
| N | `chisel:planks-oak` | 3 | variation=3 | 4 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| P | `chisel:planks-oak` | 1 | variation=1 | 6 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -12, -1, 1 | O | Carve in place with 3 forward steps. |
| -12, -1, 2 | O | Carve in place with 1 forward step. |
| -12, -1, 3 | O | Carve in place with 1 forward step. |
| -12, -1, 4 | O | Carve in place with 3 forward steps. |
| -12, -1, 5 | O | Carve in place with 1 forward step. |
| -12, -1, 6 | O | Carve in place with 1 forward step. |
| -12, -1, 7 | O | Carve in place with 3 forward steps. |
| -12, -1, 8 | O | Carve in place with 1 forward step. |
| -12, -1, 9 | O | Carve in place with 1 forward step. |
| -12, -1, 10 | O | Carve in place with 3 forward steps. |
| -13, -1, 1 | O | Carve in place with 2 forward steps. |
| -13, -1, 2 | O | Carve in place with 2 forward steps. |
| -13, -1, 3 | O | Carve in place with 2 forward steps. |
| -13, -1, 4 | O | Carve in place with 2 forward steps. |
| -13, -1, 5 | O | Carve in place with 2 forward steps. |
| -13, -1, 6 | O | Carve in place with 2 forward steps. |
| -13, -1, 7 | O | Carve in place with 2 forward steps. |
| -11, -1, 1 | O | Carve in place with 2 forward steps. |
| -11, -1, 2 | O | Carve in place with 2 forward steps. |
| -11, -1, 3 | O | Carve in place with 2 forward steps. |
| -11, -1, 4 | O | Carve in place with 2 forward steps. |
| -11, -1, 5 | O | Carve in place with 2 forward steps. |
| -11, -1, 6 | O | Carve in place with 2 forward steps. |
| -11, -1, 7 | O | Carve in place with 2 forward steps. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
