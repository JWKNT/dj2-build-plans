# Harvest Wings

**Built** · House lead · Revision 2

Anchor at the uncut center oak tile between the two new stairs, one block south of the middle machine hall step and directly north of the center light above the harvest drawers. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

A pair of stairs frames the crop drawers. From the lower hall, climb toward the fields, turn in toward the middle and cross the oak bridge to the machine hall. The original ladder stays open.
Bring two oak signs, 16 blue Tyrian blocks, four marble blocks, two lamps, four black granite stairs and four komatiite stairs. Recover the other four komatiite stairs from the two side gates. Keep the eight oak tiles for reuse.
The two northern steps overhang the lower landings. A full block or top slab under either one would obstruct the turn. The light above each dark stair marks the low side of the opening.
The plan includes the new blocks only. Use the change table to identify the eight oak tiles and four existing stairs. Check the live gallery before opening the deck.

**Walk test** · Both flights and both side gates passed in each direction. Light levels across the 15 stair and landing positions ranged from 11 to 14. All eight oak tiles were recovered. The five-block opening serves the crop drawers. The cross aisle runs four blocks north of the anchor.

| West sign | East sign |
|---|---|
| `CROP DRAWERS` | `CROP DRAWERS` |
| `-------------` | `-------------` |
| `Start at center` | `Start at center` |
| `-- Down west` | `Down east --` |

## Construction order

1. **foot** (10) Mirror the two Tyrian bases. Set the pale marble landing at the outside of each turn.
2. **approach** (4) Face south and climb two komatiite steps to each landing.
3. **turn** (8) Face the middle of the span. Fit two black granite steps and the backing for the final step. Keep the middle five columns open at ground level.
4. **shoulder** (8) Work on one side at a time. Recover the two northern steps. Fit the marble and blue stone, then project a lamp south from the blue shoulder.
5. **gate** (2) Fit each north-facing step against the marble. Keep the oak walkway one block farther south intact.
6. **bridge** (2) Remove the oak below the lamp first, then the tile under the projecting step. Open the two remaining positions from the outside in. Stand on the backing to collect the planks and return to the walkway. Face the center to set the last stair.
7. **signs** (2) Mount a sign on the south face of each inner post. Both labels point away from the center. Test both flights in both directions.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 16 |
| F | `undergroundbiomes:igneous_stone_stairs_east` | 1 | facing=east, half=bottom, shape=straight, type=black_granite | 2 |
| G | `undergroundbiomes:igneous_stone_stairs_west` | 1 | facing=west, half=bottom, shape=straight, type=black_granite | 2 |
| J | `undergroundbiomes:igneous_stone_stairs_east` | 6 | facing=east, half=bottom, shape=straight, type=komatiite | 1 |
| K | `undergroundbiomes:igneous_stone_stairs_west` | 6 | facing=west, half=bottom, shape=straight, type=komatiite | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `chisel:marble2` | 7 | variation=7 | 4 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 2 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| S | `undergroundbiomes:igneous_stone_stairs_south` | 6 | facing=south, half=bottom, shape=straight, type=komatiite | 4 |
| Z | `minecraft:wall_sign` | 3 | facing=south | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -4, 0, 0 | O | Remove after fitting the lower supports |
| -4, 1, -1 | N | Recover for the wing and gate |
| -3, 0, 0 | O | Remove after fitting the lower supports |
| -3, 1, -1 | N | Recover for the wing and gate |
| -2, 0, 0 | O | Remove after fitting the lower supports |
| -1, 0, 0 | O | Remove after fitting the lower supports |
| 1, 0, 0 | O | Remove after fitting the lower supports |
| 2, 0, 0 | O | Remove after fitting the lower supports |
| 3, 0, 0 | O | Remove after fitting the lower supports |
| 3, 1, -1 | N | Recover for the wing and gate |
| 4, 0, 0 | O | Remove after fitting the lower supports |
| 4, 1, -1 | N | Recover for the wing and gate |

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
