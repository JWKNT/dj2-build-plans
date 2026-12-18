# Sky Display

**Built** · Workshop · Revision 1

Anchor at the center section of the five-block dining table, at tabletop block height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

See [award positions and lighting](display.json) for the manual placements relative to the dining table above the gallery. The structure contains only the stonework and metal.
Move the existing Explorer of the Skies award out of the aisle and onto the center seat. Preserve its item data. Keep the space directly above the orb clear.
Reuse the old limestone cap. Bring one extra matching limestone block, one marble block and one blue panel. Leave the [soffit](../dining-soffit/) intact.
The 14 surveyed passage positions have at least three clear blocks each. Foot level light ranges from 10 to 13.

## Construction order

1. **plinth** (11) Retain all eleven soapstone blocks below and beside the center seat. Leave the lower six awards where they are.
2. **frame** (4) Fit one limestone block on each shoulder. Set the marble one block farther east and attach the blue Tyrian panel under it.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 1 |
| L | `chisel:limestone2` | 7 | variation=7 | 2 |
| M | `chisel:marble2` | 7 | variation=7 | 1 |
| S | `undergroundbiomes:metamorphic_stone` | 6 | type=soapstone | 11 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 4, -4, 3 | S | Remove the middle shoulder block to make the upper seat. |
| 4, -3, 3 | L | Move the original cap to one shoulder so the orb clears the stone. |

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
