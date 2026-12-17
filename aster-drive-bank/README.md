# Aster Drive Bank

**Built** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The northeast bay in [Aster Hall](../me-hub/) has two 2 × 4 banks. Face east from the center aisle. North is on your left. The first drive is in the lower left of the right bank. It holds three 1K cells. The starter drive at the original terminal still holds ten.
See [equipment and wiring](network.json) for the active drive, all fifteen removable blanks, the nineteen Fluix cables and the two floor openings. The Java structure contains the frame and blanks only. Keep the cabling and drive in place.
The new branch runs from the north face of the second main controller. It passes under the floor at east 2, rises behind the drive and enters its back. Keep the transport network separate. Recheck channels before each expansion. Give the other bank its own eight-channel branch.
The first three cells provide 3,072 nominal bytes and up to 189 type slots. Both drives reported power and all thirteen installed cells had live status lights at commissioning.

## Construction order

1. **cheeks** (15) Keep the two ends solid. Leave east 7 open for rear maintenance and retain the entire cable path at east 6.
2. **face** (24) The divider sits at south −7. Two lamps on the outer uprights and two in the lintel light the front. The magenta center faces the aisle.
3. **blanks** (15) Each graphite blank marks one spare drive position. Replace one at a time from the west aisle. Preserve the live drive and the frame.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 6 |
| E | `chisel:tyrian` | 13 | variation=13 | 24 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| M | `minecraft:concrete` | 2 | color=magenta | 4 |
| S | `chisel:tyrian` | 15 | variation=15 | 16 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
