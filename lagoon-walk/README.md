# Lagoon Walk

**In progress** · Frame builder · Revision 2

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The jetty branches west from the beach. Approach from open water west of the lamp. The oak boat docked between the lights and its passenger stepped onto the granite dry. Stay clear of the low slab bridge to the south.

## Construction order

1. **walk** (15) Follow the chalk and granite path to the beach stair. Retain both lamps and the two planting pockets.
2. **bridge** (3) Fit three lower oak slabs over the inlet. Leave the channel underneath open.
3. **lookout** (10) Lay the square landing with an andesite lake edge, a centered lamp and a narrow threshold.
4. **bench** (2) Face the two stone stairs east. Sit on the lower side to look west across the water.
5. **jetty** (10) Extend two rows west from the beach. Use two columns of chalk, a brick band and two columns of black granite. Align the outer edge with the mooring light.
6. **mooring** (3) Build up from gabbro to an oak fence post. Light the cap. Retain the glowstone across the jetty.
7. **seat** (2) Turn both stair backs south, keeping a continuous seat along the edge of the walk.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:andesite` | 7 | variation=7 | 6 |
| B | `minecraft:stone_stairs` | 0 | facing=east, half=bottom, shape=straight | 2 |
| F | `minecraft:torch` | 5 | facing=up | 1 |
| H | `undergroundbiomes:igneous_stone` | 1 | type=black_granite | 6 |
| J | `undergroundbiomes:igneous_brick` | 1 | type=black_granite | 2 |
| K | `undergroundbiomes:sedimentary_stone` | 1 | type=chalk | 9 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| N | `minecraft:stone_stairs` | 2 | facing=south, half=bottom, shape=straight | 2 |
| O | `minecraft:fence` | 0 | east=false, west=false, south=false, north=false | 1 |
| P | `minecraft:grass` | 0 | snowy=false | 2 |
| R | `minecraft:wooden_slab` | 0 | half=bottom, variant=oak | 3 |
| T | `chisel:cobblestone` | 7 | variation=7 | 7 |
| W | `undergroundbiomes:igneous_cobble_wall` | 4 | east=false, north=false, south=false, type=gabbro, up=false, west=false | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -9, -2, 14 | T | Reuse the former paving and tie the jetty into the walk. |
| -8, -2, 14 | T | Reuse the former paving and tie the jetty into the walk. |
| -7, -2, 14 | T | Reuse the former paving and tie the jetty into the walk. |
| -5, -1, 15 | B | Reorient the two east-facing steps so that the high edges run together along the south side. |
| -6, -1, 15 | B | Reorient the two east-facing steps so that the high edges run together along the south side. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
