# South Arcades

**Built** · Workshop · Revision 4

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Move the end posts one tile inward and leave the full south walk open. The roof continues the northern walks without repeating the last two posts.

## Construction order

1. **piers** (8) Continue the two existing post lines. Relocate displaced cactus columns to clear sand first.
2. **caps** (4) Fit the four blue caps at the same height as the northern caps.
3. **roof** (36) Extend both pairs of slab lanes to the south crossing. Use lower slabs.
4. **lamps** (4) Fit four Aqua Lamps flush with the inner slab rows. Match the pair at the crossing to the pair at the outer end.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 0 |
| Q | `divinerpg:aqua_lamp` | 0 |  | 4 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 36 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 8 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -6, 0, 22 | X | piers |
| -6, 1, 22 | X | piers |
| -6, 2, 22 | B | piers |
| 5, 0, 22 | X | piers |
| 5, 1, 22 | X | piers |
| 5, 2, 22 | B | piers |
| -5, 3, 20 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| 5, 3, 20 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| -5, 3, 14 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |
| 5, 3, 14 | L | Recover the lattice lamp with Silk Touch before fitting aqua. |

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
