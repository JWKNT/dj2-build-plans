# Wheel Narrows

**In progress** · North · Revision 1

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow the blue edges north from [Wheel Walk](../wheel-walk/). This is the southern leg of the new west approach to Aster Hall. The north end stops five blocks south of the hall centerline.
Bring 38 blue Tyrian, 26 silver Tyrian, 22 steel glass and four Aqua Lamps. Two of the glass blocks can come from the old guard.
The opening replaces two glass blocks on the Wheel Walk drawing. Fit a temporary barrier across both lanes at the north end until the turn is ready. Walk both lanes and check the light before opening.

## Construction order

1. **deck** (60) Advance north from the outer bend on Wheel Walk. Lay silver on the west lane and set a lamp in the east lane every fourth row starting at row three.
2. **rail** (30) Both sides take a single rail. Pair blue posts across each lamp row. Fit the glass between them as you go.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 38 |
| L | `divinerpg:aqua_lamp` | 0 |  | 4 |
| S | `chisel:tyrian` | 15 | variation=15 | 26 |
| V | `chisel:glass` | 9 | variation=9 | 22 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -40, 1, 20 | V | Lift with Silk Touch. Guard the opening from the path side while working. |
| -39, 1, 20 | V | Lift with Silk Touch. Guard the opening from the path side while working. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
