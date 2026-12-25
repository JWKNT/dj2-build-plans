# Dawn Corner

**Built** · House lead · Revision 1

Anchor at the northern of the two lower east-facing stone brick steps at the grand stair landing. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow the [east passage](../east-passage/) onto the XP deck. The south and east views meet at a glazed corner. Keep daylight and the recessed ceiling light clear.
The final walk-level light check covered 30 positions. The minimum was 8.

## Construction order

1. **sill** (6) Keep the existing graphite rail and both Factory bases.
2. **glass** (8) Glaze the southeast corner first. Turn the steel frame around the corner and work out to each end.
3. **jambs** (4) Exchange the torches for graphite posts with blue caps. Leave the two side openings and their far lights in place.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:factory` | 15 | variation=15 | 2 |
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| V | `chisel:glass` | 6 | variation=6 | 8 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 10, 3, 2 | R | Recover the standing torch before completing the jamb. |
| 13, 3, 0 | R | Recover the standing torch before completing the jamb. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
