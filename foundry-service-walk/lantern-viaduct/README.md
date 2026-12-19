# Lantern Viaduct

**In progress** · House lead · Revision 3

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Lantern Balcony](../lantern-balcony/), follow the center lights under the machines. The far end descends two blocks to the gold landing on the [tower stair](../../east-machine-gallery/spiral.json).
This overlay needs five removals, listed below. Leave the existing lower walk and tower stair in place. The east service opening replaces a strip of the west tower window. Recover the glass and silver band before opening the passage.
Install the [vault feed](../../east-machine-gallery/reliquary-feed.json) separately. Its covered vertical drop forms the south guard at the new landing. Keep a temporary barrier across the descent until that guard is solid.

## Walkway and tower approach

The [field survey](progress.json) confirms **275 of 296** final blocks. The walkway has three lanes through east 72. All 92 walking positions from the balcony entrance have three clear blocks above the floor. Measured block light ranges from 9 to 14.

**Keep the stair entrance closed.** At east 73 the two graphite sides are permanent. A single temporary glass panel at (73, −4, 10) closes the middle. Recover it with Silk Touch when the next crew is ready to extend the floor. Keep a barrier in place until the tower riser is enclosed.

### West span

The frames at east 46 and 52 join the machine deck. The [covered cable](../../east-machine-gallery/reliquary-feed.json) reaches east 56. Fit the next core at (57, −1, 10).

![West span showing measured light and all three covered cable faces](west-span.svg)

### East span

The last frame under the machine deck stands at east 58. Beyond it, a graphite beam links two freestanding frames at east 64 and 70. Seven of the eight Aqua Lamps are fitted. Save the last one for the lower landing.

![East span showing measured light and the reserved path under the beam](east-span.svg)

### Remaining work

Extend the beam two blocks. Build the two granite steps with their supports and side rails, install the landing lamp and connect to the blue sill. Preserve the tower window until the approach is secure. The exact remaining blocks are the rows east of 73 in [the plan](plan.json).

## Lighting plan

The four floor lights repeat every eight blocks. Three more illuminate the exposed beam, and the last one marks the foot of the stairs. A block light model using only these eight sources predicts at least 9 along the path. It assumes full emission, opaque glass and cable housings, and no light from the adjacent decks. Verify the finished surfaces in game.

![Side elevation with measured offsets and all eight new lamp positions](lighting.svg)

## Construction order

1. **deck** (155) Extend the two entry tiles into three lanes. Space the four flush Aqua Lamps eight blocks apart along the center line. Close the sides as you advance.
2. **rails** (62) Run gold-edged glass on the graphite borders. Keep both side lanes open for access to the cable.
3. **beam** (20) Connect the overhead deck edges across the four-block and sixteen-block gaps. The Fluix cable runs one block below this beam.
4. **frames** (38) Hang the first three frames from the machine deck. Close the two free-standing frames above the cable with silver shoulders.
5. **stairs** (21) Keep the east end guarded until the cable riser at east 76, south 11 is enclosed. Descend on two west-facing granite steps to the new lamp, then open the west wall onto the existing blue sill.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `divinerpg:aqua_lamp` | 0 |  | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 135 |
| G | `chisel:glass` | 4 | variation=4 | 60 |
| S | `chisel:tyrian` | 15 | variation=15 | 91 |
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
