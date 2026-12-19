# Mill Stair

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The south edge of [Aster Iris](../) overlooks the mill. This staircase connects the first pair of cyan posts to the [lower workshop deck](../../me-hub/southwest-workshop/service-deck/). It leaves the five lanes across the bridge and the service hatch intact.
The three lights in the lower floor mark the two bends. From the workshop, follow them west, south and west, then climb north. The pair of lights in the rails marks the middle of the flight.
The ends are open. Leave the cyan posts and the deck below the gates in place.

All 135 blocks matched the survey. The 41 walking positions have at least three clear blocks overhead, with light levels of 9 to 14 at foot level. Both lanes passed in both directions.

![Route and stair profile](route.svg)

## Construction order

1. **turn** (75) From the lower workshop deck, extend west. Turn south, then west again to the pair of stair lanes. Install the three floor lamps and close every outside edge before opening the lower passage.
2. **flight** (36) Work uphill from south 9 to south 4. Support each tread with graphite and flank each pair with rising side rails. Set a lamp in each side at south 7.
3. **treads** (12) Fit two north-facing black granite stairs on each row. The high side points toward the Iris.
4. **caps** (12) Cap both rails with steel glass as you go. Test all six rises before opening the upper passage.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 5 |
| E | `chisel:tyrian` | 13 | variation=13 | 80 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 1 | facing=north, half=bottom, shape=straight, type=black_granite | 12 |
| S | `chisel:tyrian` | 15 | variation=15 | 26 |
| V | `chisel:glass` | 9 | variation=9 | 12 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -21, 1, 3 | E | Open between the two cyan posts after checking the full flight. |
| -20, 1, 3 | E | Open between the two cyan posts after checking the full flight. |
| -14, -5, 5 | E | Remove after the lower turn is lit and guarded. |
| -14, -5, 6 | E | Remove after the lower turn is lit and guarded. |
| -14, -5, 7 | E | Remove after the lower turn is lit and guarded. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)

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
