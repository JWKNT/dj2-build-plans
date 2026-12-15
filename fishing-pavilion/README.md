# Fishing Pavilion

**Built** · Frame builder · Revision 2

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The deck measured 12 to 14 block light. Both north and west casts reached open water.
The stairs store straight states. The four corners connect automatically. Northwest and southeast show outer left, northeast and southwest show outer right.

## Construction order

1. **pier** (4) Turn north from the terrace lamp onto the short oak pier.
2. **deck** (9) Lay a square oak platform with a single lamp flush in the center.
3. **skirt** (8) Line the underside of the rim with charred planks. Leave clear water under the lamp.
4. **posts** (8) Set a two-block vertical spruce post on each corner.
5. **roof** (9) Slope the north and south rows inward. Turn both middle stairs toward the ceiling lamp. All eight stairs occupy the lower half.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:spruce_stairs` | 1 | facing=west, half=bottom, shape=straight | 1 |
| E | `minecraft:spruce_stairs` | 0 | facing=east, half=bottom, shape=straight | 1 |
| H | `mysticalworld:charred_planks` | 0 |  | 8 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| N | `minecraft:spruce_stairs` | 3 | facing=north, half=bottom, shape=straight | 3 |
| O | `chisel:planks-oak` | 0 | variation=0 | 12 |
| S | `minecraft:spruce_stairs` | 2 | facing=south, half=bottom, shape=straight | 3 |
| Y | `minecraft:log` | 1 | axis=y, variant=spruce | 8 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
