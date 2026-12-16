# Studio Entrance

**Built** · House lead · Revision 1

Anchor at the center of the nine seared floor tiles in the former casting bay. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [studio](../foundry-studio/) now opens onto the west aisle at floor level. This retrofit supersedes the earlier instruction to leave the old hopper run and ladder in place. Dark Tyrian and Factory vents alternate along the gallery ceiling below. All six paving tiles passed a walk test with block light levels from 8 to 10.
Leave the northwest casting line in service. The recovery list refers only to the former bay. The layer files show the final floor and its supports. Use the change list for the parts removed above it.

## Construction order

1. **soffit** (6) Fit the supports from the gallery below. Keep the rail, tank access, cable run and light sources clear.
2. **paving** (6) Work from the bend toward the former catch chest. Empty each container and replace one tile at a time.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 3 |
| F | `chisel:factory1` | 3 | variation=3 | 0 |
| H | `minecraft:chest` | 3 | facing=south | 0 |
| N | `minecraft:hopper` | 2 | enabled=true, facing=north | 0 |
| R | `minecraft:ladder` | 2 | facing=north | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 6 |
| V | `chisel:factory` | 13 | variation=13 | 3 |
| W | `minecraft:hopper` | 4 | enabled=true, facing=west | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, 4, -3 | R | Recover the unused ladder. Keep its backing pier. |
| 1, 3, -3 | R | Recover the unused ladder. Keep its backing pier. |
| 1, 2, -3 | R | Recover the unused ladder. Keep its backing pier. |
| -3, 1, 2 | F | Recover the old cover. Check the catch chest for any pieces. |
| -2, 0, 2 | W | Recover the empty hopper after the backing is in place. |
| -3, 0, 2 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, 1 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, 0 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, -1 | N | Recover the empty hopper after the backing is in place. |
| -3, 0, -2 | H | Move the original rod to Casting Stores and recover the empty chest. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
