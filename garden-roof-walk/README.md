# Garden Roof Walk

**Built** · House lead · Revision 2

Anchor at the western floor tile under the first oak arch south of the West Outlook. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The roof of the [Winter Gallery](../winter-gallery/) links the crop deck to the [Cactus Arcade](../cactus-arcade/). Both garden drawings use the same floor anchor.
Enter from the oak path between the planters and the crop beds. At the top, turn left onto the roof and follow the glass skylights north. Turn right under the first pair of Aqua Lamps to reach the cactus farm.
This drawing includes only the new steps, supports, lighting and guards. The original glass skylights and oak roof carry the walking lanes.

## Construction order

1. **support** (10) Fit the blue supports beside the planters. Leave a silver edge below the upper steps and recess an Aqua Lamp in the fourth support.
2. **flight** (6) Rise six steps to the north from the oak deck. Make the turn to the west from a full blue block at the top.
3. **guard** (51) Guard the roof perimeter and the raised side of the stair. Keep both floor tiles under the high glass clear for farm traffic.
4. **entry** (2) Finish at the southern arch. Face east from the roof and set two granite treads on oak. Open the two sill blocks behind the steps and walk both lanes.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 12 |
| E | `undergroundbiomes:igneous_stone_stairs_east` | 1 | facing=east, half=bottom, shape=straight, type=black_granite | 2 |
| G | `chisel:glass` | 9 | variation=9 | 45 |
| L | `divinerpg:aqua_lamp` | 0 |  | 1 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 1 | facing=north, half=bottom, shape=straight, type=black_granite | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 3 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 3, 7, 12 | G | Keep closed until the roof is guarded. Lift the sill directly below the paired Aqua Lamps. |
| 3, 7, 13 | S | Keep closed until the roof is guarded. Lift the sill directly below the paired Aqua Lamps. |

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

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

## Roof finish and lighting

The two treads under the southern arch open onto the cactus aisle. Both lanes and the six steps from the fields have been walked in both directions.

The [survey](survey.json) records 59 roof positions with block light from 11 to 14. Use the same anchor for the nine carved faces in the survey. Chisel the existing stone in place before setting the granite steps. The three braided blocks (5) line up with the lamps. Six arrayed brick blocks (6) mark the centers of the arches.
