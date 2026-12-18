# North Court

**Built** · Workshop · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Two five-block planters frame the three-wide path from the north stairs. The lamps illuminate the corners without disturbing the workshop ceiling below.
The path reuses all 17 floor blocks. Bring four Neon glowstone, six marble, two bronze panels, four acacia leaves, two pots and two oak saplings. The structure includes both potted saplings. Use the inventory variant of the leaves when building by hand.
The [lighting survey](path.json) records block light 11 to 14 on all 27 positions along the center aisle. Keep the path and both cross aisles clear.

The [before and after survey](coverage.json) covers 64 floor positions that stayed open. The lowest reading rose from 5 to 10.

## Construction order

1. **path** (17) Use the iron chisel in single mode on the existing Big Tiles. Run Small Tiles along the edges, crossing with Arrayed Bricks at the ends and center. Preserve the four plain tiles between bands.
2. **light** (4) Place a Neon glowstone block at each end of both beds.
3. **marble** (6) Join each pair of lights with three marble blocks.
4. **pedestals** (2) Set a bronze panel on the middle marble block of each bed.
5. **pots** (2) Stand on the adjacent marble, place each pot on its bronze pedestal and insert one oak sapling.
6. **foliage** (4) Add one acacia leaf block on each remaining marble top. Check that leaf decay is off.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 6 | variation=6 | 7 |
| F | `chisel:factory` | 14 | variation=14 | 2 |
| G | `minecraft:leaves2` | 4 | check_decay=false, decayable=false, variant=acacia | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| P | `minecraft:flower_pot` | 0 | contents=oak_sapling, custom=false, legacy_data=0 | 2 |
| R | `chisel:cobblestone` | 8 | variation=8 | 10 |
| W | `chisel:marble2` | 7 | variation=7 | 6 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
