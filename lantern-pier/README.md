# Lantern Pier

**Built** · House lead · Revision 2

Anchor at the deck midway between the two harbour lamps at west 23, north 4 from the middle stair. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

[Verified positions](progress.json) · [Harbour layout](../harbour-of-doors/)
![Route and materials](view.svg)
This walk connects the portal harbour to the beach below the hall. Walk west along the pale stripe and turn north at the lookout. Lamps mark every fifth block.
The three old blue rails now support lanterns at the bend. Preserve the two entrance lamps. The turn is shared with the revised north walk.

## Construction order

1. **link** (84) Lay the three-wide span west from the harbour. Keep the corner lights on the existing rail. Place each center lamp before continuing to the next bay.
2. **turn** (18) Widen the elbow to a five-wide lookout with clipped corners. Leave the path open to the north.
3. **shore** (53) Follow the inlaid path north to the sand. The final row meets the natural bank on the left.
4. **beacons** (8) Return the blue rails as posts. Add a fourth and fit their light caps.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `atum:limestone` | 0 |  | 59 |
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| K | `undergroundbiomes:igneous_stone` | 1 | type=black_granite | 86 |
| L | `chisel:glowstone1` | 15 | variation=15 | 14 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 1, -1 | B | Open the middle first from inside, then extend the deck. Lift the side rails after the first row is secure. Reuse on the lookout. |
| 0, 1, 0 | B | Open the middle first from inside, then extend the deck. Lift the side rails after the first row is secure. Reuse on the lookout. |
| 0, 1, 1 | B | Open the middle first from inside, then extend the deck. Lift the side rails after the first row is secure. Reuse on the lookout. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
