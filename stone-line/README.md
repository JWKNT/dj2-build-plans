# Stone Line

**Built** · Workshop · Revision 7

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Cobbleworks expansion](cobbleworks.md) · [Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Roof Spring](../forge-terrace/roof-spring/) now feeds the roof buffer directly. Mine from the east through the marked opening.

Face west at the forge. Put cobblestone in the left drawer and take stone from the drawer immediately to its right. The roof drawer still feeds the same furnace.
Fit one Ender IO item conduit at each of the four bundle positions. The structure marks locations only. Use the [connection sheet](aisle.json) for directions and locks. Leave the four spaces south of the riser clear for service.
Both inputs are locked to cobblestone. The pickup is locked to stone. Eight cobblestone through the aisle yielded eight stone. Eight more through the roof brought the total to sixteen.
The south furnace is one block above and one south of the anchor. Leave the heater and both furnaces in place. The stone frame hangs on the east face of the bronze plate directly below the anchor.

![Aisle face and the layer behind it](aisle.svg)

## Construction order

1. **pickup** (2) Seat an oak drawer facing east in the south recess. Recover the south grille. Install the outlet hopper pointing down from the furnace into the drawer.
2. **feed** (4) From the trench, direct the top hopper down into the furnace. Feed it from the west through an east-facing hopper. Place a down hopper above the elbow. Seat the buffer in the parapet with its face east toward the service walk.
3. **aisle** (5) Recover the bronze panel. Install the oak drawer and lock it to cobblestone. Extract east at the foot of the riser with redstone ignored. Insert north into the hopper at the top. Disable every other external connection.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `storagedrawers:basicdrawers` | 0 | block=full1, facing=east, variant=oak | 1 |
| C | `storagedrawers:basicdrawers` | 0 | block=full1, facing=east, variant=oak | 1 |
| E | `minecraft:hopper` | 5 | enabled=true, facing=east | 1 |
| F | `chisel:factory` | 14 | variation=14 | 0 |
| H | `minecraft:hopper` | 0 | enabled=true, facing=down | 3 |
| I | `enderio:block_conduit_bundle` | 0 | Item conduit | 4 |
| J | `chisel:factory` | 13 | variation=13 | 0 |
| P | `storagedrawers:basicdrawers` | 0 | block=full1, facing=east, variant=oak | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, 1 | J | Recover the south grille from the [forge front](../forge-front/). |
| 0, -1, 2 | F | Keep the recovered bronze panel. The aisle drawer replaces this panel. |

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

### Y +4

![Layer 4](layer-4.svg)
