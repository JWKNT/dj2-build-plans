# Crusher Truss

**Built** · House lead · Revision 2

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py crusher-truss X Y Z --reserved` with the stair anchor to locate every occupied cell.

Use the [mill stair](../mill-stair/) origin. The two light wells sit over the smooth south lane of the [crusher walk](../crusher-walk/).

The oak tile at stair offset `(-4, -1, 9)` supports the MV relay on its north face. Leave it in place when changing finishes. Two insulated spans connect the relay to the post above and the junction below. Check both links after service.

## Construction order

1. **arms** (8) Start at the three existing heads on the south wall. Extend north over the walkway. Complete the dark back of each lantern before adding a light.
2. **lights** (2) Mount an east-facing torch on each dark back. Check the light before fitting glass.
3. **rail** (9) Tie the arms together with dark Tyrian and bronze plates along the machine side.
4. **lenses** (6) Close the east and lower faces with steel-framed glass. Keep three blocks of headroom along the full aisle.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `chisel:glass` | 9 | variation=9 | 6 |
| E | `chisel:tyrian` | 13 | variation=13 | 9 |
| F | `chisel:factory` | 14 | variation=14 | 8 |
| P | `minecraft:torch` | 1 | facing=east | 2 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
