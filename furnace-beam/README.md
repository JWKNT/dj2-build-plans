# Furnace Beam

**Built** · House lead · Revision 2

Anchor at the connector above the blast furnace on the service side. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Look north from the [illuminated walkway](../crusher-walk/). Keep the [mill stair](../mill-stair/) on the left and the [engineer entrance](../engineer-niche/) on the right open.
Preserve the connector mount and the cable paths. Both preheaters and the steel output chest remain accessible. The [power plan](../press-canopy/power.json) uses the mill stair anchor.

## Construction order

1. **beam** (7) Keep the seven panels against the stone above the connector. Center the silver key between the blue runs.
2. **retained** (1) Keep the original east grille under the graphite end.
3. **jamb** (5) Replace the five stone blocks beside the east preheater. Center a silver belt between blue panels and cap the ends in graphite.
4. **corners** (3) Match the east grille on the west side. Hang a blue panel below each grille and leave three full blocks clear over both approaches.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 4 |
| J | `chisel:cobblestone2` | 0 | variation=0 | 0 |
| K | `chisel:factory1` | 3 | variation=3 | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 3, 0, 0 | J | Recover the stone from the east post. Replace one block at a time, starting at the top. |
| 3, -1, 0 | J | Recover the stone from the east post. Replace one block at a time, starting at the top. |
| 3, -2, 0 | J | Recover the stone from the east post. Replace one block at a time, starting at the top. |
| 3, -3, 0 | J | Recover the stone from the east post. Replace one block at a time, starting at the top. |
| 3, -4, 0 | J | Recover the stone from the east post. Replace one block at a time, starting at the top. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -4

![Layer -4](layer--4.svg)

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
