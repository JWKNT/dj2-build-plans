# Northwest Casting

**Installed and filled · 45 of 45 finishes · 82 of 82 equipment blocks** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

## Tool benches and ME terminal

[Bench positions and cable route](service.json) · [Java structure for the service walk](service.nbt)

Face west across the casting aisle. The purple screen above the stencil table opens ME storage. Use the crafting station beside it for recipes. The six stations share tabs. From north to south the row holds the pattern chest, part builder, stencil table, crafting station and Tool Forge. The part chest stands one block east of the pattern chest. Six racks hang above the west casting tables. The anvil sits two blocks north of the tables at (−7, 1, −10).

The screen uses one channel. The drive branch starts at (5, −1, −5). Follow 21 Fluix glass cables west under the floor, then turn up three blocks at (−16, −1, −5). Fit the terminal facing east on the last cable. Keep the gap at (1, −2, −5) clear to separate this line from tunnel transport. Before installing an eighth drive on this branch, give the screen a separate feed. Leave all cables bare.

The maintenance walk opens at (−6, −5, −5). Remove the single graphite guard there and keep its footing. The structure file starts at (−16, −6, −6) and contains the 51 walkway blocks only. Leave the two blocks above the walking surface clear. The recessed lights sit at west 8 and west 13. Walking light measured 12–14. The screen and cables need separate placement.

A transfer test moved three graphite Tyrian blocks from this terminal. The main desk showed zero remaining and then three after the blocks went back. The terminal reported one channel after use. Some intermediate glass cables continued to display zero.

## Casting floor

The [field inspection](inspection.json) confirmed clearance for all 82 equipment blocks before lighting. The pendant raised four readings above the vessel walls from 7 to 10. The aisle measured 11–14 and the plinth 9–12 before lighting. The north-facing corner hopper now sits directly under the west worklight. Recheck light after each wall course.

![Casting bay by layer](assembly.svg)

The [equipment map](equipment.json) locates 82 machine and transport blocks. The structure and numbered layers below contain the 45 architectural blocks only. Both maps use the [hall](../) floor origin.

## Using the bay

Stand in the south aisle at `(-7, 1, -3)`. Aim at the upper left corner of the controller above the conduit to open all 36 slots. Feed items through the hopper on the silver plinth to the left. Its conduit extracts from the west and inserts north on channel 2.

For ingots, use the northeast table. Check the bottom liquid in the controller first. The east lever is powered to keep the clock **off**. One manual pour puts the finished ingot in the east chest. The conduit extracts from the west and inserts south on channel 2. The clock was left disabled throughout the live test.

The west tables hold the original casts. The tool rod is north of the other table. Two basins wrap around the worklight. Five hoppers feed the low chest. A graphite block passed through the full hopper run. Check the first liquid pour on this side before a batch.

The cast chest at `(-9, 2, -9)` opens west. The first row holds the pickaxe, shovel and axe head casts. The binding, wide guard and sharpening kit sit directly below them. Leave the lid and the gap above the low chest clear.

## West collection counter

![Gold ingot and arrows pointing left to the output chest](counter.svg)

Face east from west 12. The arrows point north to the low output chest. The higher chest holds the casts. The counter covers the four northbound hoppers and leaves the westbound hopper accessible from the south. Approach the tables from the west aisle.

For repairs, the [structure](counter.nbt) gives the four plain blocks before carving. Its lowest corner is west 11, up 1, north 8. Follow the [inlay grid](counter.json) for the finished faces. From the aisle, each row runs left to right. Use single-bit mode on the west surface. Keep the other fifteen layers intact. Transfer the 160 glowstone bits from the arrows to the ingot and the 160 graphite bits in the opposite direction.

The finished counter passed a transfer test. One graphite block entered the hopper under the south basin and arrived in the low chest through all five hoppers. Both chests opened. The inspection matched 356 surrounding positions and measured block light of 12 to 14 along the eight aisle tiles.

## Commissioning record

One iron ingot traveled from the hopper into the controller. It melted into 144 mB and cast back into one ingot, which reached the east chest. The original ingot cast stayed in the table. The test used 100 mB of lava and the ingot went back to storage.

The five liquids were then returned through the east drain. The controller matched the original order and total of **3,008 mB**. These are the readings at handover.

| Bottom to top | Volume |
| --- | ---: |
| Obsidian | 864 mB |
| Blood | 200 mB |
| Stone | 72 mB |
| Gold | 432 mB |
| Aluminum | 1,440 mB |

The two fuel tanks held 2,050 and 3,500 mB. The separate reserve held 7,000 mB with output off. Five empty transfer tanks are in the upper row of [Casting Stores](casting-stores/). Spare trim goes in the bottom row. Keep both approach lanes clear.

## Vessel and finish

The nine seared floor blocks form a 3 × 3 square centered on `(-7, 1, -7)`. Four wall courses opened 9, 18, 27 and finally 36 slots. Four drains serve six faucets. The third course reuses twelve bricks from the old vessel. The fourth uses twelve new bricks. The upper wall measured 11–12 block light before the cornice went on.

Three cyan corners sit under graphite bands and silver caps. The fourth corner fits over the casting clock. Four magenta centers line up with the hall ribs.

## Construction order

1. **pendant** (2) Hang the graphite support from the magenta diagonal. Add the lattice below it before the vessel goes in.
2. **base** (19) Set the feet around the nine seared floor blocks. Keep the hopper channel and both output chests clear.
3. **worklight** (1) Set the west lamp over the corner hopper next to the basin. Test item flow to the north.
4. **tips** (7) Add the short corner posts after checking all six faucets for clearance.
5. **rim** (16) Close the cornice around the open three by three mouth. Verify both the dry vessel and the outer walkway with block light alone.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 7 |
| E | `chisel:tyrian` | 13 | variation=13 | 17 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `minecraft:concrete` | 2 | color=magenta | 4 |
| S | `chisel:tyrian` | 15 | variation=15 | 15 |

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

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)
