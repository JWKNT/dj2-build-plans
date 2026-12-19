# Lantern Viaduct

**In progress** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Lantern Balcony](../lantern-balcony/), follow the paired lights under the machines. The far end descends two blocks to the gold landing on the [tower stair](../../east-machine-gallery/spiral.json).
This overlay needs five removals, listed below. Leave the existing lower walk and tower stair in place. The east service opening replaces a strip of the west tower window. Recover the glass and silver band before opening the passage.
Install the [vault feed](../../east-machine-gallery/reliquary-feed.json) separately. Its covered vertical drop forms the south guard at the new landing. Keep a temporary barrier across the descent until that guard is solid.

## West crossing

[25 of 296 blocks installed](progress.json). The beam joins the two deck edges. Both balcony panels have been removed. The new path stops at the temporary glass rail at east 45, south 9 through 11. Leave the rail in place until work resumes. The first eight walking positions have three clear blocks overhead.

## Construction order

1. **deck** (155) Extend the two entry tiles into three lanes. The silver floor widens between pairs of lamps. Close the sides as you advance.
2. **rails** (62) Run gold-edged glass on the graphite borders. Keep both side lanes open for access to the cable.
3. **beam** (20) Connect the overhead deck edges across the four-block and sixteen-block gaps. The Fluix cable runs one block below this beam.
4. **frames** (38) Hang the first three frames from the machine deck. Close the two free-standing frames above the cable with silver shoulders.
5. **stairs** (21) Keep the east end guarded until the cable riser at east 76, south 11 is enclosed. Descend on two west-facing granite steps to the new lamp, then open the west wall onto the existing blue sill.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 125 |
| G | `chisel:glass` | 4 | variation=4 | 50 |
| L | `chisel:glowstone1` | 15 | variation=15 | 31 |
| S | `chisel:tyrian` | 15 | variation=15 | 88 |
| W | `undergroundbiomes:igneous_stone_stairs_west` | 1 | facing=west, half=bottom, shape=straight, type=black_granite | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 42, -4, 10 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 42, -4, 11 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 77, -6, 10 | S | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -5, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -4, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -7

![Layer -7](layer--7.svg)

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)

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
