# Field Arcades

**Built** · Workshop · Revision 6

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Recess both final posts one tile. Move the northeast post one tile south under the existing slab. The crossing continues west to the drawers. Verify each planted strip before placing supports. Test the two lanes and irrigation after construction.

## Construction order

1. **piers** (12) Set three two-block oak posts on each side of the north bed. Recover any displaced reeds.
2. **caps** (6) Top the six posts with blue Tyrian.
3. **roof** (40) Use lower oak slabs across both two-wide aisles. End the roof just before the market overhang.
4. **lamps** (4) Fit four Aqua Lamps flush with the inner slab rows. Match the pair at the crossing to the pair at the outer end.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 6 |
| L | `chisel:glowstone1` | 15 | variation=15 | 0 |
| Q | `divinerpg:aqua_lamp` | 0 |  | 4 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 40 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 12 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -6, 0, 12 | X | piers |
| -6, 1, 12 | X | piers |
| -6, 2, 12 | B | piers |
| 5, 0, 12 | X | piers |
| 5, 1, 12 | X | piers |
| 5, 2, 12 | B | piers |
| 5, 0, 2 | X | piers |
| 5, 1, 2 | X | piers |
| 5, 2, 2 | B | piers |
| -5, 3, 4 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| 5, 3, 4 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| -5, 3, 10 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| 5, 3, 10 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |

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
