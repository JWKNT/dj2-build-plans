# Cloud Court

**Built** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Follow [Cloud Walk](../cloud-walk/) north from the Foundry. Its center lane lines up with the white center of the floor at east 23, north 20. The court faces south. Use the same controller origin for both builds.
The brick border follows a clipped square. Eight lamps alternate between the four points of the white sun and its diagonals. Keep the three lanes at the south entrance open.
The Sun Altar stands under the gold sun at the north end. The Enchanter sits under the west arch and the Freezer under the east arch. Both inventories were reopened after the move and their fuel stacks verified.
All 245 architectural blocks matched the plan. Before the stations went in, the 163 exposed top surfaces measured block light 9 to 14. After installation, all 109 open floor positions measured 10 to 14.
The [station offsets](stations.json) use the controller origin. The three purple cubes in the views mark the working stations. They are separate from the architectural shell. The five building materials include one block of gold.
![Cloud Court from the bridge](front.svg)
![View from above the west side](court.svg)

## Construction order

1. **floor** (145) Start with the three Frozen Stone blocks immediately north of Cloud Walk. Extend the brick shoulders. Widen each successive row by two until it spans thirteen, then follow the north taper. Set each lamp flush before moving on.
2. **rim** (33) Run the low rim along the clipped edges. Keep three blocks open toward the bridge.
3. **wings** (18) Build up the two shoulders at the back. The lower pairs step down toward the entrance.
4. **arches** (26) Spring the side arches from the two ends of each straight wall. Set an Aqua Lamp over the center of each station.
5. **halo** (23) Raise the two arms from the north sill. Place the gold sun on a temporary support and remove the support. Close the ring around the top lamp.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 13 |
| B | `minecraft:gold_block` | 0 |  | 1 |
| F | `divinerpg:frozen_stone` | 0 |  | 133 |
| G | `minecraft:grass` | 0 | snowy=false | 0 |
| H | `aether_legacy:holystone_brick` | 0 |  | 32 |
| Q | `minecraft:quartz_block` | 0 | variant=default | 66 |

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

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)
