# Harvest Station

**Built** · Workshop · Revision 2

Anchor at the crafting table at the field edge. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face north from the field aisle. Place a full-depth oak drawer by hand from the aisle. The structure describes blocks only. It omits drawer tile data and all contents.

## Construction order

1. **posts** (6) Stand the two posts on the floor at the ends of the run. Leave a passage between the drawer and the east post. Cap each with chiseled oak.
2. **bench** (7) Retain the central table. Face the chest and four-compartment drawer south. Leave both lids and fronts clear.
3. **roof** (20) Use twenty lower oak slabs for the two-row canopy. Overhang the first aisle lane.
4. **labels** (2) Attach both signs to the post caps. Use HARVEST and thirteen dashes for the top two lines. On the west post add “Crop intake” and “Chest on right”. On the east add “Field storage” and “Drawer on left”.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:chest` | 3 | facing=south | 1 |
| D | `storagedrawers:basicdrawers` | 2 | block=full4, facing=south, variant=oak | 1 |
| K | `minecraft:crafting_table` | 0 |  | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 4 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 20 |
| X | `minecraft:log` | 0 | axis=y, variant=oak | 4 |
| Y | `minecraft:wall_sign` | 3 | facing=south | 2 |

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
