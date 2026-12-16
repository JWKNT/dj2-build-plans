# Foundry Service Walk

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Use the [hall](../me-hub/) origin. Enter from the lower gallery through the east rail at (6, −5, 4). The floor continues at level −6. This is a plan for a guarded maintenance walk. During construction move the entry rail one block west behind the builder. Restore it before leaving until the path has an end guard.
The two ten-block walks line up with the [foundry equipment](../aster-foundry/equipment.json) overhead. Each machine has a service position below its rear connections. The two extra positions give access from either end of the line.
Keep the three-wide east cable route clear. The [power study](power-study.json) shows candidate endpoints only. The structure contains no live wires or equipment. Check the site and test both new feeds separately before moving working machines.

## Landing

The first four sections from east 7 through 10 are in place. The lamp, three silver treads and both graphite rails account for the first [20 checked blocks](progress.json). The four light readings were 14, 13, 12 and 11 from west to east. The gallery entrance is closed while the far end is unfinished.

## Construction order

1. **east** (28) Start at the east rail of the lower gallery. Extend the first lamp from the graphite floor with the gallery closed behind you. Continue on the silver line to the junction.
2. **crossing** (12) Turn north and south beneath the road. Keep the center of the crossing clear.
3. **ore** (10) Run under all eight rear utility positions of the north bank.
4. **steel** (10) Mirror the walk under the south bank. Leave one working position beyond each end.
5. **border** (123) Add the graphite edges alongside each section before moving on.
6. **rail** (123) Close the edges as you go. Silver marks the four ends. The eastern lamp marks a future extension.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 239 |
| L | `chisel:glowstone1` | 15 | variation=15 | 17 |
| S | `chisel:tyrian` | 15 | variation=15 | 50 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 6, -5, 4 | E | Move the rail temporarily to (5, -5, 4) while fitting the first lamp and side guards. Keep the graphite floor below it. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)
