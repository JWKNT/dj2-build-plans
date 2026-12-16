# North Service

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Enter from the [lower gallery](../../me-hub/). The [first five rows](progress.json) are built. The doorway at east 1, north 6 is open. A temporary graphite rail closes the working end at north 11. Move that rail forward with the floor. Keep two clear blocks of headroom.
The [cable proposal](link.json) uses one controller for the first two banks. Keep both rear lanes clear. The other six banks retain their individual reservations.
Continue the north trunk from east 1, north 4 at height −2. Put a west-facing tunnel output on its last core. Use two cable cores on the output side, one above the other. The upper core carries the north-facing storage bus. Check spare channels and verify the tunnel pair before connecting the bus.
Run trim under the floor at north 22 from west 4 through east 4 with a controller at the midpoint. Replace only the two concealed black granite blocks directly under the bottom drawers with trim. Confirm the live controller sees both banks. Put a sample in each bank and verify that the terminal counts each once and reverses the count on withdrawal. Keep the original storage network running.

## Construction order

1. **spine** (14) Build one row at a time from the service gallery. Start with the silver center at north 7. Recess lights at north 8, 13 and 18.
2. **edge** (28) Extend each row with graphite on both sides before moving on.
3. **rail** (28) Guard both edges. Use magenta at north 10 and 16. Keep the unfinished end closed between shifts.
4. **landing** (33) Extend the deck to both banks. Recess the three crosswalk lamps at north 22.
5. **landing rail** (23) Close the outer rim and mark both ends with magenta. Keep the junction open at east 1, north 21.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 96 |
| L | `chisel:glowstone1` | 15 | variation=15 | 6 |
| M | `minecraft:concrete` | 2 | color=magenta | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 18 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, -5, -6 | E | Open only when the first floor and rails are in place. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)
