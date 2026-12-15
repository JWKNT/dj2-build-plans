# Hub East Link

**In progress** · Frame builder · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Share the [hall](../me-hub/) origin. The existing plank route runs north and south at east offset 21. It stays open in both directions. The gate lamp at (16, 0, 0) belongs to the hall. A three-wide crossing enters the five-wide east aisle.
Keep the space below the bridge open for farm and processing lines. This section ends on the west face of the plank route.

## Construction order

1. **center** (4) Walk west from the plank crossing. Place the four silver center tiles from east to west. Set the hall gate lamp from the hall plan.
2. **width** (8) Complete the two silver lanes beside the center.
3. **edge** (8) Extend a strip of graphite on both edges.
4. **rail** (8) Raise the two rails and set a pair of lights at the plank end. Walk back over all three lanes and check the junction.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 14 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| S | `chisel:tyrian` | 15 | variation=15 | 12 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
