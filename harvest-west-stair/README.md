# Harvest West Stair

**Built** · House crew · Revision 1

Anchor at the highest oak step on the west side of the crop walk. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This stair descends south from the western crop walk to the wheat floor. Keep the hatch panels upright. Each guard projects three sixteenths of a block into the stair opening.
The planting aisle measured 9–11 block light. The five steps and lower landing measured 8–12.

We walked all five steps down to the hempcrete floor and back up without jumping. The open guards leave a clear path up the middle. Keep the duct column one block east and one north of the top step intact.

### Upper sign

[Sign position and lettering](heading.json) · [Java sign structure](heading.nbt)

The oak sign faces south from the marble post. Place it three blocks north and one block above the highest tread.

```text
HARVEST
Wheat field S
Factory below
```

## Construction order

1. **lining** (17) Follow the underside of the west wall in silver Tyrian. Leave the slab one block west and one below the top step in place. Inset one gold lamp in the middle.
2. **backing** (6) Fit the oak supports on the hempcrete floor. Preserve the duct beside the stair head.
3. **treads** (5) Work from the bottom up. Face every oak stair north and check for bottom half placement before the next rise.
4. **guard** (4) Open the three oak trapdoors against the east edge of the stair. Set a silver end post on the south side. Keep the planted aisle clear.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| H | `minecraft:trapdoor` | 6 | facing=west, half=bottom, open=true | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| O | `minecraft:planks` | 0 | variant=oak | 6 |
| R | `minecraft:trapdoor` | 14 | facing=west, half=top, open=true | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 17 |
| T | `minecraft:oak_stairs` | 3 | facing=north, half=bottom, shape=straight | 5 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
