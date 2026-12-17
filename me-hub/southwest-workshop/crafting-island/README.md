# Crafting Island

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The workshop has a through route at each end. Walk along west 4 from south 4 to south 8 to pass the [crafting station](equipment.json). Stand at west 3, south 6 and face west to open it from the side. The nine crafting slots and 54 chest slots were checked from this position. The north aisle still serves both blocks.
The [hall](../../) center is the origin. Place the seven-block structure with its lowest corner at west 16, up 2, south 6. Keep the existing lamp detail over the table. The east opening measured 12 block light at foot level.
At the other end, walk between the press pier and outer rail at west 14 and 15. Leave both blocks of headroom through to the rear aisle.

## Construction order

1. **east** (3) Extend the lit beam over the crafting station and finish with graphite above the east passage. Leave the two blocks below its tip open.
2. **west** (4) Reflect the three upper blocks over the two-wide passage. Stand the silver end on the original rail at west 16.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 3 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -4, 1, 6 | E | Remove for the east passage if still present |
| -4, 2, 6 | S | Remove for the east passage if still present |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Clear the former post](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)
