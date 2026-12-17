# Amber Steps

**In progress** · House lead · Revision 1

Anchor at the center oak plank between the two flowerpots, directly below the amber keystone. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Use the [Amber Gateway](../amber-gateway/) anchor. The new steps rise south to the center of the arch. They sit on the lower oak walk, one row north of the cobblestone ledge.
Keep the cross aisle immediately north of the stairs open from one end to the other. The two southern access rows beside the [basins](../harvest-basins/) stay empty.

## Construction order

1. **lights** (4) Set blue Tyrian under the line of the piers. Move one block toward the center on each side and set a lamp at the same height.
2. **caps** (2) Place one fired clay cap over each blue block. Keep the lamps uncovered.
3. **treads** (5) Face the pavilion from the fields. Set gabbro at both edges, then dolomite. Fit a single quartz tread directly below the keystone line. The high side of each step meets the existing landing.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| D | `undergroundbiomes:sedimentary_stone_stairs_south` | 5 | type=dolomite, facing=south, half=bottom, shape=straight | 2 |
| G | `undergroundbiomes:igneous_stone_stairs_south` | 4 | type=gabbro, facing=south, half=bottom, shape=straight | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `chisel:hardenedclay1` | 0 | variation=0 | 2 |
| Q | `minecraft:quartz_stairs` | 2 | facing=south, half=bottom, shape=straight | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
