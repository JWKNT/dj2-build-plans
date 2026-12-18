# Harvest Lanterns

**Built** · House crew · Revision 1

Anchor at the northern gold light above the stone wall between the crop drawers and the east granite steps. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Both walking lanes have three blocks of clearance. Foot-level block light ranges from 9 to 12 across the twenty floor positions.

## Construction order

1. **lanterns** (6) Fit two gold lights six blocks apart along the wall. Frame each with blue Tyrian to the north and south.
2. **caps** (4) Add a silver block over each light. Join each silver block to the oak eaves with one blue block on the west. Recover the two torches after checking the lights.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 6 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| R | `minecraft:torch` | 5 | facing=up | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, -2, 3 | R | Recover after fitting both lights. |
| -1, -2, 6 | R | Recover after fitting both lights. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
