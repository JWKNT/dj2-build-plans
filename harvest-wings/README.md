# Harvest Wings

**Built** · House lead · Revision 3

Anchor at the uncut center oak tile between the two new stairs, one block south of the middle machine hall step and directly north of the center light above the harvest drawers. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

A pair of stairs frames the crop drawers. From the lower hall, climb toward the fields, turn in toward the middle and cross the oak bridge to the machine hall. The original ladder stays open.
Bring two oak signs, 16 blue Tyrian blocks, four silver Tyrian blocks, two lamps and twelve stone brick stairs. Keep the eight oak tiles and four original komatiite stairs for reuse.
The two northern steps overhang the lower landings. A full block or top slab under either one would obstruct the turn. The light above each stair marks the low side of the opening.
The change table records the original cutouts. At the finished landing leave both signs and the center oak bridge in place.

**Field check** · All twelve stone brick stairs match the facing and height in the drawing. Both lamps remain in place. Four silver Tyrian tiles mark the landings and shoulders. The cross aisle runs four blocks north of the anchor.

| West sign | East sign |
|---|---|
| `CROP DRAWERS` | `CROP DRAWERS` |
| `-------------` | `-------------` |
| `Start at center` | `Start at center` |
| `-- Down west` | `Down east --` |

## Connected stairs

[All 42 positions](stairs.json) · [Java structure](stairs.nbt)

The combined file includes the twelve stairs in these wings, eight north-facing steps at the entrance, nineteen south-facing steps along the walkway and three east-facing steps by the ovens. Count the wing stairs once. All 42 positions had two blocks of headroom and measured at least 9 block light. The row beside the cable overhangs the machine floor. Work from the aisle, keep the cable clear and leave the old support under the masonry.

## Construction order

1. **foot** (10) Mirror the two Tyrian bases. Set the silver Tyrian landing at the outside of each turn.
2. **approach** (4) Face south and climb two stone brick steps to each landing.
3. **turn** (8) Face the middle of the span. Fit two stone brick steps and the backing for the final step. Keep the middle five columns open at ground level.
4. **shoulder** (8) Work on one side at a time. Recover the two northern steps. Fit the silver Tyrian and blue stone, then project a lamp south from the blue shoulder.
5. **gate** (2) Fit each north-facing step against the silver Tyrian. Keep the oak walkway one block farther south intact.
6. **bridge** (2) Remove the oak below the lamp first, then the tile under the projecting step. Open the two remaining positions from the outside in. Stand on the backing to collect the planks and return to the walkway. Face the center to set the last stair.
7. **signs** (2) Mount a sign on the south face of each inner post. Both labels point away from the center. Test both flights in both directions.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 16 |
| F | `minecraft:stone_brick_stairs` | 0 | facing=east, half=bottom, shape=straight | 2 |
| G | `minecraft:stone_brick_stairs` | 1 | facing=west, half=bottom, shape=straight | 2 |
| J | `minecraft:stone_brick_stairs` | 0 | facing=east, half=bottom, shape=straight | 1 |
| K | `minecraft:stone_brick_stairs` | 1 | facing=west, half=bottom, shape=straight | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `chisel:tyrian` | 15 | variation=15 | 4 |
| N | `minecraft:stone_brick_stairs` | 3 | facing=north, half=bottom, shape=straight | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| R | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 0 |
| S | `minecraft:stone_brick_stairs` | 2 | facing=south, half=bottom, shape=straight | 4 |
| Z | `minecraft:wall_sign` | 3 | facing=south | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -4, 0, 0 | O | Remove after fitting the lower supports |
| -4, 1, -1 | R | Recover the old north step |
| -3, 0, 0 | O | Remove after fitting the lower supports |
| -3, 1, -1 | R | Recover the old north step |
| -2, 0, 0 | O | Remove after fitting the lower supports |
| -1, 0, 0 | O | Remove after fitting the lower supports |
| 1, 0, 0 | O | Remove after fitting the lower supports |
| 2, 0, 0 | O | Remove after fitting the lower supports |
| 3, 0, 0 | O | Remove after fitting the lower supports |
| 3, 1, -1 | R | Recover the old north step |
| 4, 0, 0 | O | Remove after fitting the lower supports |
| 4, 1, -1 | R | Recover the old north step |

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

### Y +2

![Layer 2](layer-2.svg)
