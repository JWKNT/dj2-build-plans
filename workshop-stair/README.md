# Workshop Stair

**Built** · North · Revision 1

Anchor at the lowest black granite tread between the machine floor and the workshop. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Start on the machine floor and head south toward the workshop. The stair rises six blocks. The last tread sits flush with the workshop floor.
Keep the approach on the east open. See the [Harvest Switchback](../harvest-switchback/) for the wider connection to the farms.

## Construction order

1. **rail** (10) Guard the upper opening with steel glass. Fit the lower panels clear of the vent aisle.
2. **support** (10) Fill the stair with columns one, two, three and four blocks high. Use the marked light in place of the blue plate where shown.
3. **stair** (6) Rise south one block per tread. Open the floor gradually from the north. Replace the final tile with the sixth tread.
4. **sign** (1) Face the sign south above the upper opening. Use four lines reading MACHINE FLOOR / - - - + - - - / Down the stairs / XP at the foot.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 9 |
| D | `minecraft:wall_sign` | 3 | facing=south | 1 |
| G | `chisel:glass` | 9 | variation=9 | 10 |
| L | `divinerpg:aqua_lamp` | 0 |  | 1 |
| S | `undergroundbiomes:igneous_stone_stairs_south` | 1 | facing=south, half=bottom, shape=straight, type=black_granite | 6 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 5, 2 | T | Allow headroom above the stair. |
| 0, 5, 3 | T | Allow headroom above the stair. |
| 0, 5, 4 | T | Allow headroom above the stair. |
| 0, 5, 5 | T | Replace this tile with the last black granite tread. |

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

### Y +8

![Layer 8](layer-8.svg)

### Y +9

![Layer 9](layer-9.svg)
