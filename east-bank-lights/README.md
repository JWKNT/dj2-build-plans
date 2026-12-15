# East Bank Lights

**Built** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The builder checked 137 dry tiles after installation. Light levels ranged from 8 to 13. Preserve the natural grade around the glass.

## Construction order

1. **lamps** (8) Keep the soil on each support side. Mount the wall torches and stand the one upright light on the lower ledge.
2. **glass** (8) Close each lamp with a full clear glass block level with the grass.
3. **flowers** (32) Plant two sunflowers at each lamp. Rotate the pair by the upright light to follow the slope.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `minecraft:torch` | 1 | facing=east | 1 |
| F | `minecraft:double_plant` | 0 | half=lower, variant=sunflower, facing=north | 16 |
| G | `minecraft:glass` | 0 |  | 8 |
| R | `minecraft:torch` | 5 | facing=up | 1 |
| T | `minecraft:torch` | 3 | facing=south | 6 |
| U | `minecraft:double_plant` | 10 | half=upper, variant=sunflower, facing=north | 16 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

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
