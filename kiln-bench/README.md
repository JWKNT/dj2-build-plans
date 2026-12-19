# Kiln Bench

**Built** · Workshop · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

This station faces the [kiln road](../kiln-road/). Use the same forge anchor. Keep the existing alloy smelter and kiln stack in place.
Check that the quern has no contents or unfinished work before lifting it. Set it back on the lower drawer facing west. Leave the spinning wheel in place facing east.
Use seven birch boards and two chests to craft both drawers together. The structure shows cabinet geometry only. Fit the birch drawers by hand and preserve the machines and inventories separately.
The [access checks](access.json) record seven visible targets from each of two standing positions. Keep both tool tops, the wheel output and all four drawer fronts within reach.

The [third lane](passage.json) passes below the west stair rail. The steps and working machines stay in place. The silver cap and lamp now hang above the aisle. Read the Stone Line sign on the east post. All three lanes have two clear blocks throughout, with light from 10 to 13 at foot level.

## Construction order

1. **back** (5) Extend the existing dark stone wall by one column behind the quern. Keep the service path west of the wall clear.
2. **cap** (2) Rework both plain Tyrian blocks from West Dispatch into blue plates. Fit the pair under the ceiling above the tools.
3. **drawers** (2) Fit two full-depth birch double drawers facing east. Place the first on the former quern tile and mount the second on the side of the stone wall above the wheel. Leave one full block of air between the wheel and its drawer.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone2` | 0 | variation=0 | 5 |
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| D | `storagedrawers:basicdrawers` | 1 | block=full2, facing=east, variant=birch | 2 |
| Q | `atum:quern` | 4 | facing=west | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, -2, -11 | Q | Move the empty quern one block up onto the new cabinet. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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
