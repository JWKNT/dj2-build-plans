# Aster Drive Bank

**Built** · House lead · Revision 4

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face east from the center aisle of [Aster Hall](../me-hub/). The right bank holds two powered drives in a vertical pair beside the magenta divider. The upper drive holds ten 1K cells. The lower drive holds eight 1K and two 4K cells. Both drives are powered. All twenty bays are occupied.

![Slot map and storage capacity](capacity.svg)

## Capacity and access

The lower drive gained 9,216 bytes and 189 type slots. The first seven cells stayed in place. From the top left, read each pair of bays left to right. Bays 8 and 9 now hold 4K cells. Bay 10 holds a 1K cell.

At the final check there were 11,260 free bytes and 238 unused type slots across both drives. These are separate limits. A new item needs both a free type slot and room for its data on the same cell. Hover over individual cells to diagnose a failed deposit. The first check was taken after removing the spare component for crafting.

### Reserved drive pair

Stand in the central aisle facing east. Use the two graphite blocks immediately to the **right of the powered drives**, at E5 S−5 on levels 1 and 2. Both blocks are still in place. Keep the two walking lanes clear and leave the magenta divider intact.

Two inspections traced the entire branch from the north face of the controller to the lower drive. All 19 glass cables carried two channels each on the same route. The west spur at E5 S−5 on level −1 carried zero. That leaves six of eight channels available on this branch, enough for both new drives. The [equipment map](network.json) lists each reading in path order.

Check the channel load again before installing. Replace the bottom blank first. The live cable already touches its east face. Confirm that all three drives come online before replacing the upper blank. Expect four channels in use after the second drive comes online. Keep the other bank on a separate branch.

## Cell order

Use the 4K item component for the first cell. To supply the other two cells from scratch, make five 1K components using 20 Certus Quartz Crystals, 20 Conductive Iron Ingots and five Logic Processors. Combine four of those components with four more Conductive Iron Ingots and one Calculation Processor to make the second 4K component. Reserve the last 1K component for its own cell.

Pulverize 15 Certus Quartz Crystals and combine the dust with 12 glass for six Quartz Glass. For each cell, put two Quartz Glass in the upper corners, three steel ingots along the bottom and the component in the center. Fill the three remaining slots with redstone.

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
