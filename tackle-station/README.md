# Tackle Station

**In progress** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Route light measured 11 to 13. The seat measured 11 to 12.

## Construction order

1. **deck** (8) Lay a two-wide oak landing with a single inset lamp in front of the bench.
2. **posts** (4) Fit two oak posts at the east end of the landing.
3. **roof** (8) Use a single layer of lower oak slabs over the whole landing.
4. **seat** (2) Turn two stone stairs south so the seat looks north over the lake.
5. **locker** (1) Place the rod chest beside the seat, facing west. Check that it opens.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:chest` | 4 | facing=west | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| N | `minecraft:stone_stairs` | 2 | facing=south, half=bottom, shape=straight | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 7 |
| R | `minecraft:wooden_slab` | 0 | variant=oak, half=bottom | 8 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 4 |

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
