# Harvest Station

**In progress** · House lead · Revision 3

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The lamps divide the clerestory into three bays. Both aisles and the passage beside the drawer stay open. Face north to read the labels. The structure omits sign lettering and container contents.

## Construction order

1. **posts** (6) Retain both oak posts and their end blocks.
2. **bench** (7) Retain the lit worktop, chest, table and four-compartment drawer.
3. **labels** (2) Keep the south-facing signs on the posts. Crop intake is at the west end and field storage at the east.
4. **beam** (10) Remove both rows of oak slabs for reuse. Join the two end posts with a silver beam, blue ends and two black blocks below the lamps.
5. **windows** (10) Install three pairs of steel-framed windows, two amber lights and blue end frames.
6. **cap** (10) Align the dark ribs with the lamps and posts. Fit blue panels over the windows.
7. **eaves** (20) Fit the twenty recovered oak slabs along the two sides of the cap. Keep every slab in the lower half.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 10 |
| C | `minecraft:chest` | 3 | facing=south | 1 |
| D | `storagedrawers:basicdrawers` | 2 | block=full4, facing=south, variant=oak | 1 |
| E | `chisel:tyrian` | 13 | variation=13 | 6 |
| F | `chisel:glass` | 9 | variation=9 | 6 |
| K | `minecraft:crafting_table` | 0 |  | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| O | `chisel:planks-oak` | 0 | variation=0 | 4 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 20 |
| S | `chisel:tyrian` | 15 | variation=15 | 6 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 4 |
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
