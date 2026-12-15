# Stone Line

**Built** · Workshop · Revision 3

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This retrofit replaces the south grille of the [forge front](../forge-front/). The north grille and batch furnace stay in service. Keep the recovered grille and upper stone panel.
The existing south furnace is one block above and one south of the anchor. Leave it and its heater in place. The intake is behind the andesite return. Keep the aisle clear.
Use empty single drawers. Check both faces after loading. Test one batch of cobble and verify the same count of stone in the east drawer.

## Construction order

1. **pickup** (2) Seat an oak drawer facing east in the south recess. Recover the south grille. Install the outlet hopper pointing down from the furnace into the drawer.
2. **feed** (3) From the trench, direct the top hopper down into the furnace. Feed it from the west through an east-facing hopper. Set the cobble drawer above that elbow with its front facing west.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `storagedrawers:basicdrawers` | 0 | block=full1, facing=west, variant=oak | 1 |
| E | `minecraft:hopper` | 5 | enabled=true, facing=east | 1 |
| H | `minecraft:hopper` | 0 | enabled=true, facing=down | 2 |
| J | `chisel:factory` | 13 | variation=13 | 0 |
| P | `storagedrawers:basicdrawers` | 0 | block=full1, facing=east, variant=oak | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, 1 | J | Recover this grille from the previous forge front for reuse. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)
