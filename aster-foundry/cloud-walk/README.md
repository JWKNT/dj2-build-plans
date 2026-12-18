# Cloud Walk

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Take the [Lantern Crossing](../../hub-east-link/lantern-crossing/) to the [Foundry](../). Turn north at east 23. The brick lines frame the three lanes toward [Cloud Court](../cloud-court/).
This plan supersedes the three rail pieces listed below. Keep the floor beneath them.
All 27 walking positions measured block light 11 to 14.

## Construction order

1. **light** (1) Move the middle lamp up one block and two east. Leave the cyan post by the Lantern Crossing in place.
2. **paving** (45) Extend from the north rim of the Foundry. Each row spans five blocks. Follow the chevrons toward the ridge.
3. **parapet** (22) Raise both parapets with each row. Cap the two pairs of Aqua Lamps in Holystone Brick.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 4 |
| E | `chisel:tyrian` | 13 | variation=13 | 0 |
| F | `divinerpg:frozen_stone` | 0 |  | 31 |
| H | `aether_legacy:holystone_brick` | 0 |  | 32 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 23, 1, -4 | L | Move the gold lamp to the eastern post with Silk Touch. |
| 22, 1, -4 | E | Reclaim the panel after both new parapets are in place. |
| 24, 1, -4 | E | Reclaim the panel after both new parapets are in place. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
