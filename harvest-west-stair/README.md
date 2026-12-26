# Harvest West Stair

**Built** · House crew · Revision 3

Anchor at the highest stone brick step on the west side of the crop walk. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This stair descends south from the western crop walk to the wheat floor. Keep the hatch panels upright. Each guard projects three sixteenths of a block into the stair opening.
The blue band follows the underside of the stone brick steps. Graphite Tyrian fills the triangle below it. From the top step down, block light measured 10, 12, 14, 12, 10. The bottom landing measured 11.
We tested the full flight in both directions. Leave the two [garden lanes](../hub-service-walk/farming/#west-stair-garden) open at the top.

### Upper sign

[Sign position and lettering](heading.json) · [Java sign structure](heading.nbt)

The oak sign faces south from the marble post. Place it three blocks north and one block above the highest tread.

```text
HARVEST
Wheat field S
Factory below
```

## Construction order

1. **lining** (17) Inset a pair of gold lamps above the existing light in the silver wall. Preserve the slab at the top.
2. **backing** (6) Use three blue Tyrian blocks directly under the middle three steps. Fill the three remaining spaces with graphite Tyrian. Keep both wall signs visible.
3. **treads** (5) Place five Stone Brick Stairs facing north, bottom half. Work upward from the hempcrete. Fit the highest step against the landing to keep the gap below it open.
4. **guard** (4) Open the three oak trapdoors against the east edge of the stair. Set a silver end post on the south side. Keep the planted aisle clear.
5. **soffit** (9) Fit nine solid oak planks under the walkway. Leave the rail bed on their east side intact.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 3 |
| D | `chisel:tyrian` | 13 | variation=13 | 3 |
| H | `minecraft:trapdoor` | 6 | facing=west, half=bottom, open=true | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| O | `minecraft:planks` | 0 | variant=oak | 9 |
| R | `minecraft:trapdoor` | 14 | facing=west, half=top, open=true | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 15 |
| T | `minecraft:stone_brick_stairs` | 3 | half=bottom, shape=straight, facing=north | 5 |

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
