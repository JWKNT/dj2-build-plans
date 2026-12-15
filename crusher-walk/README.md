# Crusher Walk

**Built** · House lead · Revision 3

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py crusher-walk X Y Z --reserved` with the stair anchor to locate every occupied cell.

The [engineer entrance](../engineer-niche/) and [mill stair](../mill-stair/) now share a marked walking lane. Use the mill stair as the anchor here.
The [machine canopy](../east-machine-canopy/) supplies the backing for all nine replacement tiles. Check it from below before lifting oak. The iron chest must stay connected to the furnace outlet.

## Construction order

1. **inside** (18) Continue the Fancy oak border along the exposed machine faces.
2. **outside** (14) Keep the outer oak border up to the light and the new stone bay.
3. **ends** (4) Use Nailed Panel to mark both ends and the two inside corners.
4. **turns** (6) Place paired bronze Factory plates and a blue Tyrian tile at each turn. Replace one board at a time from an adjacent position.
5. **walk** (6) Center the Factory grille between two Ornate Steel glass panels. Align each window with an Aqua Lamp in the canopy below. For revision 2 installations, chisel both Steel-Framed panes in place to Ornate Steel. Fit graphite Tyrian at the ends and a stone turn beside the stair.
6. **bay** (3) Extend the stone toward the pickup and place the striped marker on the west side of the steel chest.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| F | `chisel:factory` | 14 | variation=14 | 4 |
| G | `chisel:glass` | 6 | variation=6 | 2 |
| K | `chisel:planks-oak` | 2 | variation=2 | 32 |
| N | `chisel:planks-oak` | 3 | variation=3 | 4 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 3 |
| V | `chisel:factory` | 13 | variation=13 | 1 |
| Y | `chisel:factory` | 6 | variation=6 | 1 |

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
| -2, -1, 9 | O | Carve in place. |
| -1, -1, 9 | O | Carve in place. |
| 0, -1, 9 | O | Carve in place. |
| 1, -1, 9 | O | Carve in place. |
| 2, -1, 9 | O | Carve in place. |
| 3, -1, 9 | O | Carve in place. |
| 4, -1, 9 | O | Carve in place. |
| 0, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 1, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 2, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 3, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 4, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 5, -1, 2 | O | Lift one board, check the support, recover the oak and fit the replacement. |
| 1, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |
| 2, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |
| 3, -1, 1 | K | Lift one board, check the support, recover the oak and fit the replacement. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)
