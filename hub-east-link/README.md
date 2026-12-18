# Hub East Link

**Built** · Frame builder · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

**Crossing update** · Apply the [Lantern Crossing](lantern-crossing/) over the original shell at east 17–22. Its outer rails replace the narrower approach shown below. Keep the old floor.

Share the [hall](../me-hub/) origin. The old plank route at east offset 21 is gone. The crossing now opens into the [foundry landing](../aster-foundry/). The end rail is at east 44. Two hazard panels mark the center of the end rail. See the [gate overlay](../me-hub/gates.json). The gate lamp at (16, 0, 0) belongs to the hall. A three-wide crossing enters the five-wide east aisle.
Keep the space below the bridge open for farm and processing lines. Keep the central three tiles clear at the crossing.

The region snapshot matches all 28 blocks. A second check from the bridge confirmed the 20 exposed blocks. The eight edge blocks sit under the rails. All twelve walking tiles were clear, with block light of at least 12.

## Construction order

1. **center** (4) Work outward from the hall. Place the four silver center tiles from west to east. Set the hall gate lamp from the hall plan.
2. **width** (8) Complete the two silver lanes beside the center.
3. **edge** (8) Extend a strip of graphite on both edges.
4. **rail** (8) Raise the two rails and set a pair of lights at the outer end. Retain both end lamps beside the open crossing.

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

## Foundry road signs

The [two signs](signs.json) face north from the graphite rail on the south side of the road. The sign near the hub points east to the foundry. The sign at the far end points west to storage. Both are mounted outside the central three lanes.

| East 25 | East 42 |
|---|---|
| `ASTER FOUNDRY` | `ME HUB` |
| `- - - + - - -` | `- - - + - - -` |
| `East` | `West` |
| `Ore and Steel` | `Storage` |
