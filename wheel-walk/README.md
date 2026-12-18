# Wheel Walk

**Built** · House lead · Revision 3

Anchor at the eastern graphite floor tile in the north doorway of the West Arcade opposite the lookout stair. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Press Balcony](../press-balcony/), turn right at the mountain to reach [Kiln Road](../kiln-road/). The middle stair leads between the two waterwheels to the presses.
The deck and ribs take 88 blue Tyrian, 54 silver Tyrian, 32 steel glass, 15 bronze Factory blocks and eight Aqua Lamps. Reuse the existing komatiite stair.
Both lanes continue through to the workshop. The single step between the wheels was recovered from the press end of the passage. All three entrances were walked in both directions.
The [light survey](light.json) covers 54 walking positions with three blocks of headroom. Block light ranged from 11 to 14.
Both lanes at the outer bend now open north to [Wheel Narrows](../wheel-narrows/). The earlier light survey covers the three original approaches.

## Construction order

1. **deck** (107) Run the silver lanes north from the amber guard. Turn east beside the wheels. Inset the eight Aqua Lamps as you go.
2. **rail** (66) Fit both edges in each section before continuing. Use steel glass between blue posts and bronze caps. Close the two short returns at the wheel entrance. Leave both silver lanes through the outer bend clear to the north.
3. **ribs** (24) Raise the four blue ribs above the bronze. Fit two silver blocks across the top of each opening. Leave the views across the wheels and the mountain open.
4. **stair** (1) Set the original step between the silver columns. Climb north to the outer path. Walk the three approaches and check light under the ribs.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 88 |
| C | `chisel:cobblestone2` | 0 | variation=0 | 0 |
| F | `chisel:factory` | 14 | variation=14 | 15 |
| G | `erebus:amber_glass` | 0 |  | 0 |
| L | `divinerpg:aqua_lamp` | 0 |  | 8 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 1 |
| P | `chisel:factory` | 15 | variation=15 | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 54 |
| T | `minecraft:torch` | 2 | facing=west | 0 |
| V | `chisel:glass` | 9 | variation=9 | 32 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 1, -10 | G | Start at the west lane. Close off the approach while extending the walk. |
| 0, 1, -10 | G | Start at the west lane. Close off the approach while extending the walk. |
| 9, 0, -17 | V | Replace the glass stop with the recovered north-facing step after fitting both guards. |
| 9, 0, -11 | N | Move the komatiite step to the far end of the passage. |
| 16, 1, -21 | C | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 16, 2, -21 | P | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 16, 3, -21 | P | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 16, 1, -20 | C | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 16, 2, -20 | V | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 16, 3, -20 | V | Open both lanes to the Kiln Road only after the outside edge is safe. Reclaim the silver post. |
| 9, 2, -17 | T | Recover the torch at the opening once the deck lamp is lit. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
