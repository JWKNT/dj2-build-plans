# Lantern Viaduct

**In progress** · House lead · Revision 4

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Lantern Balcony](../lantern-balcony/), follow the center lights under the machines. The far end descends two blocks to the gold landing on the [tower stair](../../east-machine-gallery/spiral.json).
The two new lanes line up with the west window at south 9 and 10. Keep the original spiral, both sills and the southwest pier. The eight changes below include the two panels already removed at the balcony.
Install the [vault feed](../../east-machine-gallery/reliquary-feed.json) separately. Its covered vertical drop forms the south guard at the new landing. Keep a temporary barrier across the descent until that guard is solid.

## Walkway and tower approach

The [field survey](progress.json) confirms **278 of 300** final blocks. The wider stair uses the full width of the window. One graphite block that counted toward the narrower design now serves as a temporary guard.

The final two graphite beam blocks and both gold-edged glass caps at east 74 are in place. The remaining 22 blocks form the stair, supports and rails. Keep both guards at east 73, height −4 in place until the stairs and cable enclosure are secure. Recover the graphite at south 9 and the glass at south 10 with Silk Touch. Leave the graphite at south 11 in place.

The [west span](west-span.svg) and [east span](east-span.svg) show all 92 walking positions checked after fitting the cable. Block light measured 9 to 14. The 34 cores at east 42 through 75 have graphite covers on the north and underside. Four silver covers on the south face mark the floor lamps. The cable turns down along the tower pier. The last fitted core at (76, −5, 11) still needs its north cover. The feed still needs its connection to the vault.

The [lighting plan](lighting.svg) shows the center lane. With both stair lanes built, the model predicts a minimum of 9 across 100 walking positions. Check the stairs again in the world after removing the guards.

## Construction order

1. **deck** (155) Extend the two entry tiles into three lanes. Space the four flush Aqua Lamps eight blocks apart along the center line. Close the sides as you advance.
2. **rails** (62) Run gold-edged glass on the graphite borders. Keep both side lanes open for access to the cable.
3. **beam** (20) Connect the overhead deck edges across the four-block and sixteen-block gaps. The Fluix cable runs one block below this beam.
4. **frames** (38) Hang the first three frames from the machine deck. Close the two free-standing frames above the cable with silver shoulders.
5. **stairs** (25) Keep the east end guarded until the cable riser at east 76, south 11 is enclosed. Fit two rows of west-facing granite stairs, two blocks wide. Match the blue and silver sills at the tower. Open both lanes only after the guards are secure.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 132 |
| G | `chisel:glass` | 4 | variation=4 | 62 |
| S | `chisel:tyrian` | 15 | variation=15 | 94 |
| W | `undergroundbiomes:igneous_stone_stairs_west` | 1 | facing=west, half=bottom, shape=straight, type=black_granite | 4 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 42, -4, 10 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 42, -4, 11 | G | Recover with Silk Touch from the enclosed balcony. Extend the floor and close each edge before opening the route. |
| 77, -6, 10 | S | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -5, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -4, 10 | G | Recover from the completed stair landing. Keep the blue sill at height −7. |
| 77, -6, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |
| 77, -5, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |
| 77, -4, 9 | G | Recover from inside the tower behind a temporary guard. Keep the silver sill and the north edge of the window. |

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
