# Loft Guard

**Built** · Workshop · Revision 2

Anchor at the center section of the five-block dining table, at tabletop block height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This continues the [Dining Guard](../dining-guard/) around the loft above the [Glass Passage](../glass-passage/). Both guards use the dining table as their origin.
Bring fifteen prismarine bricks, four Big Tile diorite and four Workshop Lamps. Work from the roof side and leave the stair landing clear.
The north edge faces the glass gallery. The east return ends against the existing stone block. Keep that block in place.
The full run and its two existing ends were verified in place.
All four standing torches were recovered. Block light at the 152 [survey positions](lighting.json) ranged from 9 to 14, including the tops of the guards.

## Construction order

1. **north** (19) Start beside the existing stair guard. Space the four white piers six blocks apart, set a lamp halfway along each bay and fill the gaps with prismarine bricks.
2. **east** (4) Turn south from the last pier. Place two bricks, one lamp and one brick to meet the stone end of the dining guard.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| D | `chisel:diorite` | 7 | variation=7 | 4 |
| P | `minecraft:prismarine` | 1 | variant=prismarine_bricks | 15 |
| T | `minecraft:torch` | 5 | facing=up | 0 |
| W | `divinerpg:workshop_lamp` | 0 |  | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -10, 6, -11 | T | Recover once the four Workshop Lamps are lit. |
| -10, 6, -7 | T | Recover once the four Workshop Lamps are lit. |
| -5, 6, -11 | T | Recover once the four Workshop Lamps are lit. |
| -5, 6, -7 | T | Recover once the four Workshop Lamps are lit. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +6

![Layer 6](layer-6.svg)
