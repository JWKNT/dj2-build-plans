# Cloud Court

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow [Cloud Walk](../cloud-walk/) north from the Foundry. Its center lane lines up with the white center of the floor at east 23, north 20. The court faces south. Use the same controller origin for both builds.
The brick border follows a clipped square. Eight lamps alternate between the four points of the white sun and its diagonals. Keep the three lanes at the south entrance open.
The Sun Altar will stand at the north end. The other two stations face each other across the sun. Keep all three machines available at their existing stations until the court is ready.
Floor phase only. The open edges are under construction. Keep clear of the drop until the parapets are in place.

## Construction order

1. **floor** (145) Start with the three Frozen Stone blocks immediately north of Cloud Walk. Extend the brick shoulders. Widen each successive row by two until it spans thirteen, then follow the north taper. Set each lamp flush before moving on.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 8 |
| F | `divinerpg:frozen_stone` | 0 |  | 83 |
| G | `minecraft:grass` | 0 | snowy=false | 0 |
| H | `aether_legacy:holystone_brick` | 0 |  | 32 |
| Q | `minecraft:quartz_block` | 0 | variant=default | 22 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 21, 0, -14 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |
| 21, 0, -15 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |
| 21, 0, -16 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |
| 21, 0, -17 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |
| 21, 0, -18 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |
| 21, 0, -19 | G | Lift just the turf in the paving layer. Leave the hillside underneath. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)
