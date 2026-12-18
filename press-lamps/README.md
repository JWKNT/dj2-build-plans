# Press Lamps

**Built** · Workshop · Revision 1

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Cable and window clearance](keep.json)

The lamps face the [press canopy](../press-canopy/). The charger moved to the workshop. The north window now faces the [Press Balcony](../press-balcony/).
The builder confirmed four standing torches. A second inspection found all ten glass blocks and measured 9 to 12 light along the aisle.

The oak tile at stair offset `(-4, -1, 9)` supports the MV relay on its north face. Leave it in place when changing finishes. Two insulated spans connect the relay to the post above and the junction below. Check both links after service.

## Construction order

1. **recess** (4) Move each wall torch onto the solid base inside its pillar. Work one pillar at a time.
2. **face** (4) Place a steel glass block in each former torch position facing the press.
3. **sides** (6) Join the three southern lanterns with glass. Keep the north end open. Fit the additional pane on the south side of the north pillar as shown in the repair table.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| R | `minecraft:torch` | 5 | facing=up | 4 |
| S | `chisel:glass` | 9 | variation=9 | 10 |
| V | `chisel:factory` | 15 | variation=15 | 0 |
| W | `minecraft:torch` | 1 | facing=east | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -14, 2, 1 | V | Exchange the silver middle block for a standing torch. |
| -13, 2, 1 | W | Move the torch into the pillar before fitting the glass. |
| -14, 2, 4 | V | Exchange the silver middle block for a standing torch. |
| -13, 2, 4 | W | Move the torch into the pillar before fitting the glass. |
| -14, 2, 7 | V | Exchange the silver middle block for a standing torch. |
| -13, 2, 7 | W | Move the torch into the pillar before fitting the glass. |
| -14, 2, 10 | V | Exchange the silver middle block for a standing torch. |
| -13, 2, 10 | W | Move the torch into the pillar before fitting the glass. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +2

![Layer 2](layer-2.svg)

## North window repair

These two replacements supersede the original machine clearance. The structure file still describes the lamps. Measure the window from the same stair anchor.

| East | Up | South | Replacement |
|---|---|---|---|
| -14 | 1 | 2 | Graphite Tyrian, `chisel:tyrian@13` |
| -14 | 2 | 2 | Steel glass, `chisel:glass@9` |
