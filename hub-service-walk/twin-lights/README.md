# Twin Lights

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [service hatch](../), turn south to the XP room. Each pair of lights lines up across three lanes. At the second pair, turn west to follow the branch toward the workshop.
This addition supersedes the east guard on the original walk. For a fresh build, keep its graphite floor stripe and omit the old guard once the outer edge is secure. The north threshold is two blocks wide. The XP entrance is three blocks wide.
The XP door has four clear blocks of height across three lanes. Both blue lamps sit at eye level. Follow the silver lanes up to the tank and turn west for the transfer stairs.
The central walk has block light 10 to 14. The gate was walked in both directions on all three lanes. Of 539 positions compared at the XP end, only the six gate positions changed. All 18 tank blocks, 11 drains and the shower stayed in place.

![Finished deck and turn to the workshop](walk.svg)

The [Thermal processing room](../thermal/) replaces three pieces of the east guard at E7 S11–13. Follow that plan after completing this walk. Use the three black granite steps to descend one block. The relay above the center lane leaves two blocks of headroom.

## Construction order

1. **deck** (28) Start at the XP end. Add a graphite sill to the east and a silver lane against the old guard. Leave the old guard standing.
2. **rail** (14) Above the sill, place an Aqua lamp opposite each gold floor light. Fill the spaces between and beyond the lamps with graphite. Check the light across the silver lane before opening both thresholds and the divider.
3. **gate** (4) After opening the divider, use two of its panels above the east gate lamp. Fit the west lamp in place of the torch. Open the third lane last.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 5 |
| F | `chisel:factory` | 15 | variation=15 | 0 |
| R | `chisel:tyrian` | 13 | variation=13 | 27 |
| S | `chisel:tyrian` | 15 | variation=15 | 14 |
| T | `minecraft:torch` | 5 | facing=up | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 5, -5, 6 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 7 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 8 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 9 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 10 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 11 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 12 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 13 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 14 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 15 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 16 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 17 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 18 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 19 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 20 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 5, -5, 21 | R | Recover the panel after the outer guard is complete. Keep the floor. |
| 3, -4, 21 | T | Replace this torch with the west Aqua lamp. |
| 6, -4, 21 | T | Take down the torch when both gate lights are lit. |
| 6, -5, 21 | F | Remove only the raised pedestal. Keep the rust floor underneath. |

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
