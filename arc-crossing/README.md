# Arc Crossing

**Built** · House lead · Revision 3

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This crossing links the [east machine bay](../east-machine-canopy/) with the main stair. Keep the three-wide passage clear and the north end open to the waterfall view.
The guard at the south end is the original bridge wall. Do not remove it. Both existing silver portal frames stay in place.

## Construction order

1. **footings** (3) From the service level, fit three limestone supports below the south sill. Leave the duct and machine fittings clear.
2. **lamps** (2) Light both arched openings with Aqua Lamps in the recessed keystones. Reclaim the sill torches.
3. **deck** (30) Extend the blue and marble floor from the sill to the stair wall. Use bronze corners and a steel-glass viewing panel over the valley.
4. **guard** (5) Fit a three-wide steel-glass rail at the north end. Raise both corners one block higher.
5. **steps** (3) Open the south lane through the stone wall. Replace the dark sill above the limestone with three komatiite stairs rising east.
6. **parapet** (3) Reuse the three dark Tyrian sill blocks between the marble posts beside the lookout. Leave the glass lamp opposite in place.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 2 |
| B | `chisel:tyrian` | 11 | variation=11 | 16 |
| C | `chisel:cobblestone` | 7 | variation=7 | 0 |
| E | `chisel:tyrian` | 13 | variation=13 | 3 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| G | `chisel:glass` | 9 | variation=9 | 6 |
| K | `undergroundbiomes:igneous_stone_stairs_east` | 6 | facing=east, half=bottom, shape=straight, type=komatiite | 3 |
| L | `chisel:limestone2` | 7 | variation=7 | 3 |
| M | `chisel:marble2` | 7 | variation=7 | 9 |
| T | `minecraft:torch` | 5 | facing=up | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, 1, -9 | T | Recover once the new lamp is lit. |
| 1, 1, -14 | T | Recover once the new lamp is lit. |
| 5, 1, -10 | C | Open only after the full deck and north guard are in place. |
| 5, 1, -9 | C | Open only after the full deck and north guard are in place. |
| 5, 1, -8 | C | Open only after the full deck and north guard are in place. |
| 1, 0, -10 | E | Keep the supports below. Replace each sill with its stair. |
| 1, 0, -9 | E | Keep the supports below. Replace each sill with its stair. |
| 1, 0, -8 | E | Keep the supports below. Replace each sill with its stair. |
| 5, 1, -14 | C | Replace one at a time with the recovered dark sill. |
| 5, 1, -13 | C | Replace one at a time with the recovered dark sill. |
| 5, 1, -12 | C | Replace one at a time with the recovered dark sill. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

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
