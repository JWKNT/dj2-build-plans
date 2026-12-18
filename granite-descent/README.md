# Granite Descent

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Three shallow steps descend north from [Cedar Span](../cedar-span/) to a landing between the two outcrops. The paired white strips continue the marble of the bridge.
Close the approach one row behind the end of the bridge before removing the three marble blocks. Leave both prismarine corners intact. Reuse the marble along the lower landing.

## Construction order

1. **core** (11) Seat four columns of Strange Sand on the natural black granite. The first column rests three blocks higher than the others.
2. **stringer** (12) Run graphite Tyrian down both sides. Seat the outside treads on the graphite blocks flanking the sand.
3. **flight** (9) Fit nine black granite stairs from below. Each tread faces uphill toward the south. The top step sits level with the end of Cedar Span.
4. **deck** (20) Set a light at the foot of the stair. Lay the marble strips to either side and add a second light on the center line.
5. **rail** (17) Pair the lights at the first and last steps. Keep the full end rail across the lower landing until the garden is ready.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `atum:sand` | 0 |  | 11 |
| E | `chisel:tyrian` | 13 | variation=13 | 32 |
| L | `divinerpg:aqua_lamp` | 0 |  | 8 |
| S | `undergroundbiomes:igneous_stone_stairs_south` | 1 | type=black_granite, facing=south, half=bottom, shape=straight | 9 |
| W | `chisel:marble2` | 7 | variation=7 | 9 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -27, 1, -22 | W | Move the end guard down to the lower landing. |
| -26, 1, -22 | W | Move the end guard down to the lower landing. |
| -25, 1, -22 | W | Move the end guard down to the lower landing. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
