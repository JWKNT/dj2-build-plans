# Aster Iris

**Built** · House lead · Revision 3

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Mill Stair](mill-stair/) is open between the two cyan posts on the south edge nearest the west gate. Follow the floor lights to the lower workshop deck.

![The west crossing and north balcony](crossing.svg)

The five lanes at the west gate of [Aster Hall](../me-hub/) open onto an eleven-block-wide overlook. The floor echoes the petals in the hall vault. Stand on the central light and look north toward the ridge or south to the mill.
Turn south at the three lights to reach [Wheel Narrows](../wheel-narrows/). The two silver lanes continue to [Wheel Walk](../wheel-walk/) and the presses. The outer bend looks back along the whole crossing.
The three lanes between the magenta piers now lead north to [Cedar Span](../cedar-span/) and its ridge balcony.
All five west lanes are open. The survey before the north gate opened checked 149 walking positions with three blocks of clear headroom. The lowest block light was 10. The gold light in the floor marks the threshold.

## Construction order

1. **floor** (203) Work west from the hall. Keep the entrance closed behind you. Lay the silver lanes first and fit the lamps as you go. Match the cyan diamond around the magenta center.
2. **guard** (51) Close the sides of each row before going farther. Keep both ends guarded until the turn connects to Wheel Narrows. Keep three lanes open between the magenta piers on the north side.
3. **crest** (21) Set the silver caps along the passage. Frame the outlooks with paired magenta and graphite posts. Check the light and walk all three approaches.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:glowstone1` | 15 | variation=15 | 0 |
| C | `minecraft:concrete` | 9 | color=cyan | 32 |
| E | `chisel:tyrian` | 13 | variation=13 | 143 |
| L | `divinerpg:aqua_lamp` | 0 |  | 11 |
| M | `minecraft:concrete` | 2 | color=magenta | 12 |
| S | `chisel:tyrian` | 15 | variation=15 | 77 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -16, 1, -2 | E | Recover the temporary west rail after securing the landing. |
| -16, 1, -1 | E | Recover the temporary west rail after securing the landing. |
| -16, 1, 0 | A | Save the gold lamp with Silk Touch. Keep its twin in the floor. |
| -16, 1, 1 | E | Recover the temporary west rail after securing the landing. |
| -16, 1, 2 | E | Recover the temporary west rail after securing the landing. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)
