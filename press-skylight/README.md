# Press Skylight

**Built** · Workshop · Revision 3

Anchor at the westernmost silver rib where it meets the first steel-framed window above the press walk. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Two three-pane windows follow the walkway toward the library. The same frame returns over the two-pane window in the gate. Six silver blocks from the original roof remain in the ribs.
The first light in the arch is ten blocks east of the anchor. The structure starts one west, two down and two north of the anchor. The central path below the glazing has four clear blocks of headroom. Keep the conduit and cable runs accessible from below.
Set the Workshop Lamp flush with the graphite at the western corner. The two blocks above this corner measured 14 and 13 block light.

## Construction order

1. **ribs** (12) Run the three silver ribs across the walkway at four-block intervals. Preserve both relays and the wire between them.
2. **beam** (11) Join the southern ends with graphite Tyrian. Finish the west end with a Workshop Lamp over the stair.
3. **gate** (14) Fit the corner brackets below the stone lintels. Frame the roof opening in silver above four dark shoulders.
4. **glass** (8) Fit the steel-framed glass flush with the ribs. Check the stair entrances and light at floor level.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| D | `chisel:tyrian` | 13 | variation=13 | 18 |
| G | `chisel:glass` | 9 | variation=9 | 8 |
| S | `chisel:tyrian` | 15 | variation=15 | 18 |
| W | `divinerpg:workshop_lamp` | 0 |  | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 0, 2 | D | Replace the end block from below and keep the relay connections clear. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

## Lower Works cable

The [19 Fluix cable positions](lower-works.json) use the same anchor. Install these by hand below the press walk. The structure file contains the roof and gate only.

Face north from the lower aisle. Both rows are two blocks north of the anchor. Each column is one block. The western end is on the left.

```text
East offset    02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17
Six below       .  .  +  +  +  +  +  +  +  +  +  +  +  +  +  +
Seven below     +  +  +  .  .  .  .  .  .  .  .  +  .  .  .  +
```

A plus marks a glass cable. Leave the lower gaps open. Keep the five original connections at offsets 2, 3, 4, 13 and 17. Check both storage buses, both export buses, the import bus and the terminal after maintenance. Keep the quartz fiber in place and all cable faces accessible.
