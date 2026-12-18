# Cedar Span

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller in Aster Hall. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Stand at the center lamp of [Aster Iris](../aster-iris/) and look north. Three lit frames lead to a balcony over the ridge.
Leave the two tall magenta piers at the entrance in place. The three middle lanes are open. All 48 walking positions had light levels of 11 to 14. Leave the marble guard at the far end in place.

## Construction order

1. **walk** (85) Start at the north overlook. Set the center tile first, then work out to the graphite edges. The floor lights alternate sides.
2. **rail** (31) Close the edges as you build each row. Keep the three marble blocks across the ridge end until there is a protected way down.
3. **ribs** (33) Raise the paired marble and prismarine piers. Work inward at the top and fit an Aqua Lamp in the middle of each span.
4. **cedar** (16) Plant red cedar leaves on the low walls. Keep the gaps between them open to the view.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 34 |
| H | `totemic:cedar_leaves` | 0 | check_decay=false, decayable=true, transparent=false | 16 |
| L | `divinerpg:aqua_lamp` | 0 |  | 8 |
| M | `minecraft:concrete` | 2 | color=magenta | 0 |
| P | `minecraft:prismarine` | 1 | variant=prismarine_bricks | 51 |
| S | `chisel:tyrian` | 15 | variation=15 | 0 |
| W | `chisel:marble2` | 7 | variation=7 | 56 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -27, 1, -5 | S | Recover the low guard. Leave the floor intact. |
| -26, 1, -5 | M | Recover the low guard. Leave the floor intact. |
| -25, 1, -5 | S | Recover the low guard. Leave the floor intact. |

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

### Y +4

![Layer 4](layer-4.svg)
