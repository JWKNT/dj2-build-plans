# Aster Drive Bank

**Built** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face east from the center aisle of [Aster Hall](../me-hub/). The right bank holds two powered drives in a vertical pair beside the magenta divider. The upper drive holds the original ten 1K cells. The lower drive holds seven 1K cells with three bays still available. Both drives are powered.

![Slot map and capacity at the latest expansion](capacity.svg)

At installation, the cells had 225 unused type slots and 6,141 bytes free in total. Each cell has its own limits. A cell with all 63 type slots occupied can still accept more of the same items if space remains. A cell out of bytes cannot take another item type even if a type slot is unused.

Open each drive and hover over each cell to check both limits. Use the [equipment map](network.json) for bay assignments, fourteen blanks, nineteen Fluix cable positions and both floor openings. The structure contains only the frame and blanks.

The branch leaves the north face of the second main controller. It passes under the floor at east 2, rises behind the drive and enters its back. Keep the transport network separate. Give the other bank its own eight-channel branch.

## Construction order

1. **cheeks** (15) Maintain the two ends and keep east 7 clear for maintenance.
2. **face** (24) Keep the lit outer uprights, magenta center and continuous lintel. The divider is at south −7.
3. **blanks** (14) Each of the fourteen graphite blanks marks one spare drive position. Replace one at a time from the west aisle after checking channels.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 6 |
| E | `chisel:tyrian` | 13 | variation=13 | 23 |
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
