# Crusher Walk

**Built** · House lead · Revision 1

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py crusher-walk X Y Z --reserved` with the stair anchor to locate every occupied cell.

Align with the [mill stair](../mill-stair/). The two blue tiles mark the ends of the passage past the tank.
Keep existing boards in place when changing their pattern. The six metal pieces are the only replacements.

## Construction order

1. **inside** (18) Chisel the existing oak along the three exposed machine faces to Fancy. Leave the clear walking lane smooth.
2. **outside** (17) Repeat the pattern along the stair and window walls. Stop at the light, the iron chest and the tank.
3. **ends** (4) Use Nailed Panel to mark both ends and the two inside corners.
4. **turns** (6) Place paired bronze Factory plates and a blue Tyrian tile at each turn. Replace one board at a time from an adjacent position.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| K | `chisel:planks-oak` | 2 | variation=2 | 35 |
| N | `chisel:planks-oak` | 3 | variation=3 | 4 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 6, -1, 1 | O | Replace with metal. |
| 5, -1, 1 | O | Replace with metal. |
| 6, -1, 2 | O | Replace with metal. |
| 6, -1, 9 | O | Replace with metal. |
| 5, -1, 9 | O | Replace with metal. |
| 6, -1, 8 | O | Replace with metal. |
| -2, -1, 3 | O | Carve in place. |
| -1, -1, 3 | O | Carve in place. |
| 0, -1, 3 | O | Carve in place. |
| 1, -1, 3 | O | Carve in place. |
| 2, -1, 3 | O | Carve in place. |
| 3, -1, 3 | O | Carve in place. |
| 4, -1, 3 | O | Carve in place. |
| 5, -1, 3 | O | Carve in place. |
| 6, -1, 3 | O | Carve in place. |
| -1, -1, 7 | O | Carve in place. |
| 0, -1, 7 | O | Carve in place. |
| 1, -1, 7 | O | Carve in place. |
| 2, -1, 7 | O | Carve in place. |
| 3, -1, 7 | O | Carve in place. |
| 4, -1, 7 | O | Carve in place. |
| 5, -1, 7 | O | Carve in place. |
| 6, -1, 7 | O | Carve in place. |
| 5, -1, 4 | O | Carve in place. |
| 5, -1, 5 | O | Carve in place. |
| 5, -1, 6 | O | Carve in place. |
| 7, -1, 2 | O | Carve in place. |
| 7, -1, 3 | O | Carve in place. |
| 7, -1, 4 | O | Carve in place. |
| 7, -1, 5 | O | Carve in place. |
| 7, -1, 7 | O | Carve in place. |
| 7, -1, 8 | O | Carve in place. |
| 7, -1, 9 | O | Carve in place. |
| -2, -1, 1 | O | Carve in place. |
| -1, -1, 1 | O | Carve in place. |
| 1, -1, 1 | O | Carve in place. |
| 2, -1, 1 | O | Carve in place. |
| 3, -1, 1 | O | Carve in place. |
| -2, -1, 9 | O | Carve in place. |
| -1, -1, 9 | O | Carve in place. |
| 0, -1, 9 | O | Carve in place. |
| 1, -1, 9 | O | Carve in place. |
| 2, -1, 9 | O | Carve in place. |
| 3, -1, 9 | O | Carve in place. |
| 4, -1, 9 | O | Carve in place. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
