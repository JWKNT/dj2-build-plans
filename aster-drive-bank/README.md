# Aster Drive Bank

**Built** · House lead · Revision 5

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

**[What ME can make](menu.md)** · Every item on request, with its ingredients.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face east from the center aisle of [Aster Hall](../me-hub/). The right bank holds two powered drives in a vertical pair beside the magenta divider. The upper drive holds ten 1K cells. The lower drive holds eight 1K and two 4K cells. Both drives are powered. All twenty bays are occupied.

![Slot map and storage capacity](capacity.svg)

## Capacity and access

The lower drive gained 9,216 bytes and 189 type slots. The first seven cells stayed in place. From the top left, read each pair of bays left to right. Bays 8 and 9 now hold 4K cells. Bay 10 holds a 1K cell.

At the final check there were 11,260 free bytes and 238 unused type slots across both drives. These are separate limits. A new item needs both a free type slot and room for its data on the same cell. Hover over individual cells to diagnose a failed deposit. The first check was taken after removing the spare component for crafting.

### Reserved drive pair

Stand in the central aisle facing east. Use the two graphite blocks immediately to the **right of the powered drives**, at E5 S−5 on levels 1 and 2. Both blocks are still in place. Keep the two walking lanes clear and leave the magenta divider intact.

Before the first crafting machines went in, the controller supplied the two drives and a terminal on the west spur. The [equipment map](network.json) records those readings. Budget four more channels for two interfaces, the CPU and Pattern Terminal. That leaves one of eight on this branch. Add only one drive here until a channel moves to another feed. Recheck at the controller before expanding. Glass cable readings can stay stale until a block update.

## First autocrafting bay

![Crafting machines, both interface inventories and branch budget](bay.svg)

Stand on the east side of the drive wall. The 1k CPU sits on the left and the ME Interface on the right. The Molecular Assembler sits directly above the interface. Both machines reported active and powered. Two Acceleration Cards are in the assembler. Leave east 8 and 9 open for service. The first five slots make ME Interfaces, both cores, Industrial Machine Chassis and Industrial Dye Blend. Slots six through eight make both kinds of quartz glass and Blank Patterns. Slot nine makes Simple Machine Chassis. Three Pattern Expansion Cards in the first three upgrade sockets give the interface 36 slots. Slots ten through twelve make Steel Casings, Machine Blocks and Machine Frames. Slots thirteen through fifteen make the components and storage for a second independent 1k CPU. Slot sixteen makes Polished Stone. Slot seventeen makes Grout. Slots eighteen and nineteen make Stone Gears and Infinity Bimetal Gears. Slots twenty through twenty-two make Dark Bimetal Gears, Simple SAG Mills and SAG Mills. Slots twenty-three through twenty-five make Cobblestone Slabs, Blocks of Coal and Furnaces. Slots twenty-six and twenty-seven make Simple Alloy Smelters and Alloy Smelters. The fourth row has Basic, Advanced, Pattern Expansion and Capacity Cards in slots 28 to 31. Slot 32 makes chests using birch from the sawmill. Slots 33 and 34 make birch slabs and pistons. Slot 35 makes Fluix Seeds. Quartz Fiber fills slot 36. The second interface shares the assembler on its north face and makes ME Glass Cable, ME Covered Cable and ME Smart Cable in its first three slots. The north interface has three Pattern Expansion Cards and 36 of 36 slots in use. Slots four through ten supply tools, tables and both assembler recipes. Slots eleven and twelve make both bimetal gear upgrades. Slots thirteen and fourteen each yield four crystals per operation. Slots fifteen through eighteen make the Machine Case and its crafted components. Slot six of the original interface uses Certus Quartz Dust. Request both GP Powder and RF Powder through the shared [South Works interface](patterns.md#south-works). See the [recipe list and order test](patterns.md). The Pattern Terminal is recessed above the CPU. Its smart cable reads one channel.

[Equipment positions](autocrafting.json) · [Machine overlay](autocrafting.nbt) · [Future tower plan](towers.md)

The machine overlay starts at east 7, up 1, north 7. The second Molecular Assembler sits at this origin under the north interface. Both assemblers touch both interfaces. The second has no Acceleration Cards. Leave the light below it in place. Fit one Fluix smart cable at east 6, up 2, north 5. Mount the Pattern Terminal on its east face. Supply the cards and encoded patterns separately. The two existing cable ends behind the machines also serve the drives. Leave them connected. Both west graphite panels remain in place. Their positions are reserved.

## Cell order

Use the 4K item component for the first cell. To supply the other two cells from scratch, make five 1K components using 20 Certus Quartz Crystals, 20 Conductive Iron Ingots and five Logic Processors. Combine four of those components with four more Conductive Iron Ingots and one Calculation Processor to make the second 4K component. Reserve the last 1K component for its own cell.

Pulverize 15 Certus Quartz Crystals and combine the dust with 12 glass for six Quartz Glass. For each cell, put two Quartz Glass in the upper corners, three steel ingots along the bottom and the component in the center. Fill the three remaining slots with redstone.

The branch leaves the north face of the second main controller. It passes under the floor at east 2, rises behind the drive and enters its back. Keep the transport network separate. Give the other bank its own eight-channel branch.

## Construction order

1. **cheeks** (15) Use east 8 and 9 for maintenance. The first autocrafting equipment occupies two places along east 7.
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
