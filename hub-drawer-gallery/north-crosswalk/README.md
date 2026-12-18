# North Crosswalk

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow [North Service](../north-service/) to the first crosswalk. Pass through the center of the north rail. The flush light at north 29 marks the new intersection directly below the upper aisle.
The two side arms end beneath the third pair of drawer banks. Keep the trim, controller and existing storage bus in place. Leave space above the center lane for the fourth pair’s connection. The magenta panel at north 34 closes the walk until the next bay is ready.

## Construction order

1. **line** (33) Follow the silver path from north 24 to north 34. Recess the light at north 29.
2. **branch** (24) At the light, run a silver arm four blocks in each direction. Frame both with graphite.
3. **rail** (39) Close both sides as you advance. Mark the three ends in magenta. Reuse the panel from north 23.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 74 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| M | `minecraft:concrete` | 2 | color=magenta | 3 |
| S | `chisel:tyrian` | 15 | variation=15 | 18 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, -5, -23 | M | Move the middle rail panel to the new north end. Keep the graphite floor below it. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)
