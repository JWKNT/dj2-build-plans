# Press Canopy

**Built** · Workshop · Revision 1

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py press-canopy X Y Z --reserved` with the stair anchor to locate every occupied cell.

Align with the [mill stair](../mill-stair/). Keep the [space beneath the output chest](../press-spares/) open.
Keep the center lane open. The metal press sends finished parts to the iron chest.

The oak tile at stair offset `(-4, -1, 9)` supports the MV relay on its north face. Leave it in place when changing finishes. Two insulated spans connect the relay to the post above and the junction below. Check both links after service.

## Overhead feed

Use the mill stair anchor and count east, up, south. The MV relay at `(-3, 6, 8)` hangs from a silver Factory panel. Two bare MV coils connect the post at `(-7, 5, 10)` through that relay to the mill at `(4, 4, 0)`. A direct connection would cut through the canopy and hanger. The structure file contains the trim only. A third span runs from the mill junction to the second relay at `(1, 6, 4)` under a blue Tyrian beam. Two insulated MV leads descend from the second relay to the machine connectors at `(0, 2, 5)` and `(2, 2, 4)`. These replace both diagonal feeds from the mill junction. The power file includes the cable paths and both ceiling mounts.

Check wire positions in game before scaffolding. Keep clear of the energized lines, including the lower cables by the hazard panels. After work overhead, check all five spans and confirm the forge heats without fuel.

## Construction order

1. **canopy** (18) Run two dark Tyrian strips over the press aisle and cap each end in blue.
2. **hangers** (8) Suspend the canopy with four two-block pairs of iron bars. Use the existing glass and clay roof above the bars.
3. **lights** (3) Hang three lanterns from the inner row, spaced three blocks apart.
4. **border** (12) Frame the stair landing in dark Tyrian. Run the longer strip to the hazard panels and end the short return at the crusher feet.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| E | `chisel:tyrian` | 13 | variation=13 | 26 |
| I | `minecraft:iron_bars` | 0 | north=false, south=false, east=false, west=false | 8 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| Q | `immersiveengineering:metal_decoration2` | 4 | _0multiblockslave=false, facing=north, int_4=0, type=lantern | 3 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -6, -1, 6 | O | Exchange the original oak for a dark tile. |
| -3, -1, 1 | O | Exchange the original oak for a dark tile. |
| -4, -1, 1 | O | Exchange the original oak for a dark tile. |
| -6, -1, 2 | O | Exchange the original oak for a dark tile. |
| -6, -1, 5 | O | Exchange the original oak for a dark tile. |
| -5, -1, 1 | O | Exchange the original oak for a dark tile. |
| -3, -1, 3 | O | Exchange the original oak for a dark tile. |
| -6, -1, 1 | O | Exchange the original oak for a dark tile. |
| -6, -1, 4 | O | Exchange the original oak for a dark tile. |
| -6, -1, 7 | O | Exchange the original oak for a dark tile. |
| -3, -1, 2 | O | Exchange the original oak for a dark tile. |
| -6, -1, 3 | O | Exchange the original oak for a dark tile. |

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

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
