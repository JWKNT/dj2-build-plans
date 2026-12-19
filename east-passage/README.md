# East Passage

**Built** · House lead · Revision 1

Anchor at the northern of the two lower east-facing komatiite steps at the grand stair landing. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Shower Steps](shower-steps/) give the XP bank a direct route to the raised room through the north side aisle. The [Shower Window](shower-window/) guards the drop at the east end of the steps.

The straight route connects the lower landing to the XP deck. Both lanes passed in both directions. Walk north before the second rise for the side aisle.
The sill, silver walk and blue border are existing surfaces. The four new stairs take komatiite stair items with metadata 6.

## Construction order

1. **threshold** (2) Retain both masonry sill blocks under the old glass.
2. **rise** (2) Face both komatiite steps east. Each spans an open drop.
3. **span** (10) Preserve both rows of silver Tyrian and the north turn at the far end.
4. **deck** (4) Keep the blue border. Fit both steps against it and walk both lanes each way.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| E | `chisel:tyrian` | 13 | variation=13 | 0 |
| F | `minecraft:torch` | 2 | facing=west | 0 |
| G | `minecraft:glass` | 0 |  | 0 |
| K | `undergroundbiomes:igneous_stone_stairs_east` | 6 | facing=east, half=bottom, shape=straight, type=komatiite | 4 |
| Q | `chisel:tyrian` | 0 | variation=0 | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 2 |
| V | `chisel:tyrian` | 7 | variation=7 | 10 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 1, 0 | Q | Recover the head block first. |
| -1, 0, 0 | G | Clear one pane at a time and verify the stone sill below. |
| 0, 0, 0 | F | Clear the wall torch immediately before fitting this tread. |
| 6, 1, 0 | E | Exchange the graphite rim for a tread from the west. |
| -1, 1, 1 | Q | Recover the head block first. |
| -1, 0, 1 | G | Clear one pane at a time and verify the stone sill below. |
| 0, 0, 1 | F | Clear the wall torch immediately before fitting this tread. |
| 6, 1, 1 | E | Exchange the graphite rim for a tread from the west. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
