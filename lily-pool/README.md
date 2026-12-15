# Lily Pool

**Built** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The builder walked the finished edge and measured block light from 8 to 13.

## Construction order

1. **chalk** (9) Wrap the west and south edges and turn one block east at the north end.
2. **lamp** (2) Seal the wall light under clear glass.
3. **pool** (8) Keep eight still water blocks.
4. **lilies** (5) Leave the three gaps between lily pads open.
5. **margin** (3) Frame the west corners with peony and tall grass.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| G | `minecraft:glass` | 0 |  | 1 |
| J | `minecraft:torch` | 4 | facing=north | 1 |
| K | `undergroundbiomes:sedimentary_stone` | 1 | type=chalk | 9 |
| N | `minecraft:double_plant` | 5 | half=lower, variant=paeonia, facing=north | 1 |
| U | `minecraft:double_plant` | 10 | half=upper, variant=sunflower, facing=north | 1 |
| V | `minecraft:waterlily` | 0 |  | 5 |
| W | `minecraft:water` | 0 | level=0 | 8 |
| Y | `minecraft:tallgrass` | 1 | type=tall_grass | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
