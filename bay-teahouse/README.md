# Bay Teahouse

**In progress** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The deck and four corner posts are in. The frame builder has the roof. Keep two clear lanes at the north entrance. Landing steps, seating and trusses will follow.

## Construction order

1. **piers** (8) Seat the southwest pier on the sand footing. Keep all seven submerged logs upright.
2. **deck** (25) Run the birch stripe from the landing to the lake. Use oak logs at all four corners.
3. **posts** (12) Continue the corner posts three blocks above the deck.
4. **roof** (49) Face every stair inward, bottom half. Run the clear glass ridge north to south.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| G | `minecraft:glass` | 0 |  | 7 |
| I | `chisel:planks-birch` | 0 | variation=0 | 5 |
| O | `chisel:planks-oak` | 0 | variation=0 | 16 |
| Q | `minecraft:sand` | 0 | variant=sand | 1 |
| R | `minecraft:oak_stairs` | 0 | facing=east, half=bottom, shape=straight | 14 |
| U | `minecraft:spruce_stairs` | 0 | facing=east, half=bottom, shape=straight | 7 |
| V | `minecraft:spruce_stairs` | 1 | facing=west, half=bottom, shape=straight | 7 |
| W | `minecraft:oak_stairs` | 1 | facing=west, half=bottom, shape=straight | 14 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 23 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -5

![Layer -5](layer--5.svg)

### Y -4

![Layer -4](layer--4.svg)

### Y -3

![Layer -3](layer--3.svg)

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

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)
