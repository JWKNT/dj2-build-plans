# Service Deck

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Use the [workshop](../) floor anchor. Reach this landing through the hatch by the terminal. The two layers sit below the main floor.
Guard the approach during construction. Open one block in the west rail at south 5 when ready to extend the deck. Keep the corner pillar at south 6 intact. Close the entrance between shifts until the outer guard is complete.
All five inscribers face north. The two remaining cable positions are above the tile between the two eastern lamps. Recover the silver tile beneath the eastern machine before installing the last two connections. Keep the access lanes clear.

## Construction order

1. **border** (22) Begin at west 7, south 5. Extend the border along south 4, then around the other three edges as the floor advances.
2. **floor** (18) Leave three open walking lanes under the row of machines. Set four lattice lamps at west 8 and 12, south 5 and 7.
3. **guard** (21) Close the perimeter as each edge goes in. Keep one entrance at west 7, south 5. Check all nineteen walking positions for headroom and light.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 43 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| S | `chisel:tyrian` | 15 | variation=15 | 14 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -6, -5, 5 | E | Move this rail to the outer edge when starting work. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)
