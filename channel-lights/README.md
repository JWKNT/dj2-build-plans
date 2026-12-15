# Channel Lights

**In progress** · Frame builder · Revision 1

Anchor at the center floor tile of Pearl House. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Approach from the west along the center of the slip. The two pairs frame five clear tiles across the lake.

## Construction order

1. **floats** (4) Place two pairs of charred planks on the lake surface, six tiles apart along the channel.
2. **lamps** (4) Place one light on each float, flush with the height of the house floor. Clear the temporary walk.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| H | `mysticalworld:charred_planks` | 0 |  | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)
