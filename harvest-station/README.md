# Harvest Station

**Built** · House lead · Revision 4

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The table divides the counter into a chest side and a drawer side. Leave the lid clear and the opening by the drawer free. Keep the sign text and container contents in place.

## Construction order

1. **posts** (6) Set silver Factory panels under the two oak sign caps. Replace one post at a time.
2. **bench** (7) Inlay a blue panel on each side of the crafting table. Keep the chest, two lights and drawer accessible.
3. **labels** (2) Keep the south-facing signs on the posts. Crop intake is at the west end and field storage at the east.
4. **beam** (10) Remove both rows of oak slabs for reuse. Join the two end posts with a silver beam, blue ends and two black blocks below the lamps.
5. **windows** (10) Install three pairs of steel-framed windows, two amber lights and blue end frames.
6. **cap** (10) Align the dark ribs with the lamps and posts. Fit blue panels over the windows.
7. **eaves** (20) Fit the twenty recovered oak slabs along the two sides of the cap. Keep every slab in the lower half.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 12 |
| C | `minecraft:chest` | 3 | facing=south | 1 |
| D | `storagedrawers:basicdrawers` | 2 | block=full4, facing=south, variant=oak | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| F | `chisel:glass` | 9 | variation=9 | 6 |
| K | `minecraft:crafting_table` | 0 |  | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| O | `chisel:planks-oak` | 0 | variation=0 | 2 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 20 |
| S | `chisel:tyrian` | 15 | variation=15 | 6 |
| V | `chisel:factory` | 15 | variation=15 | 4 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 0 |
| Y | `minecraft:wall_sign` | 3 | facing=south | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -4, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| -4, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| -3, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| -3, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| -2, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| -2, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| -1, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| -1, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 0, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 0, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 1, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 1, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 2, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 2, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 3, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 3, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 4, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 4, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| 5, 3, 0 | R | Recover before building the beam. Reuse on the eaves. |
| 5, 3, 1 | R | Recover before building the beam. Reuse on the eaves. |
| -4, 0, 0 | X | Replace during the posts phase. |
| -4, 1, 0 | X | Replace during the posts phase. |
| 5, 0, 0 | X | Replace during the posts phase. |
| 5, 1, 0 | X | Replace during the posts phase. |
| -1, 0, 0 | O | Replace during the bench phase. |
| 1, 0, 0 | O | Replace during the bench phase. |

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
