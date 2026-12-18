# Cactus Arcade

**Built** · House lead · Revision 2

Anchor at the northernmost glowstone block on the west rail of the upper cactus farm. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The three arches face the [Winter Gallery](../winter-gallery/) roof. Reach the inside from the [Cactus Entry](../cactus-entry/). The glass uprights sit directly over the original glowstone, five blocks apart.
Read the elevation from north to south. The dots stay open. The existing rail is one block below the bottom row.
```text
.BLLB.BLLB.BLLB.
BS..SBS..SBS..SB
G....G....G....G
G....G....G....G
```

The [lighting survey](light.json) records 24 aisle positions and 16 positions above the arches. Readings were 11 to 14 after the temporary steps came down.

## Construction order

1. **posts** (12) Stand two steel glass blocks on each of the four lights in the rail. Finish each post with a blue Tyrian plate.
2. **arches** (18) Extend a silver panel into each opening from both posts. Put a blue plate on each panel, then set a pair of Aqua Lamps between the plates. Remove the temporary steps and check lighting above the arch and on the path.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 10 |
| G | `chisel:glass` | 9 | variation=9 | 8 |
| L | `divinerpg:aqua_lamp` | 0 |  | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 6 |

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
