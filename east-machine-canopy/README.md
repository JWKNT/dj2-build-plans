# East Machine Canopy

**Built** · House lead · Revision 2

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The three by five opening is centered over the machine. Leave it clear for maintenance. The original wood remains above the canopy.
The [relay bay](../relay-bay/) and the [west canopy](../turbine-canopy/) share this ladder reference. Leave the power connections and the covered light at the west end in place.

## Construction order

1. **rim** (26) Keep both west corners. Join the steel glass cover and blue lamp mount to a blue perimeter with bronze and silver accents.
2. **lining** (14) Install the two dark strips and the four silver corners around the opening.
3. **grille** (6) Center a row of three vents at each end of the opening.
4. **feet** (2) Hang bronze fittings under the two east corners.
5. **lamp** (1) Suspend an Aqua Lamp from the southeast fitting. Keep three clear blocks below it.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 1 |
| B | `chisel:tyrian` | 11 | variation=11 | 16 |
| E | `chisel:tyrian` | 13 | variation=13 | 10 |
| F | `chisel:factory` | 14 | variation=14 | 8 |
| G | `chisel:factory1` | 3 | variation=3 | 6 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| V | `chisel:factory` | 15 | variation=15 | 8 |
| Y | `chisel:factory` | 6 | variation=6 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 1, -8 | R | Recover the torch after lighting the pendant. |
| -1, 0, -8 | Y | Remove the striped stand and check the floor. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)
