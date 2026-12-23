# Lantern Viaduct

**Built** · House lead · Revision 4

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [Lantern Balcony](../lantern-balcony/), follow the center lights under the machines. The far end descends two blocks to the gold landing on the [tower stair](../../east-machine-gallery/spiral.json).
The two new lanes line up with the west window at south 9 and 10. Keep the original spiral, both sills and the southwest pier. The eight changes below include the two panels already removed at the balcony.
Install the [vault feed](../../east-machine-gallery/reliquary-feed.json) separately. Give the south edge of the landing its own solid guard. Keep a temporary barrier across the descent during the work and leave the cable accessible from the service side.

The [Lantern stair](../../aster-foundry/#lantern-stair) now opens the north rail at east 43–44. Build the stair before the upper rails. The original structure below still contains the two rail blocks at the foot of the stair.

## Upper rails and eaves

[148 additions and clearance](upper-rails.json) · [Java structure](upper-rails.nbt) · [Stair and chevrons](../../aster-foundry/#road-inlay)

From the east exit of Aster Hall, follow the signs for the Lantern Viaduct. Turn south under the two gold chevrons. At the foot of the stairs, turn left for the tower or right for the balcony and steel walk.

![Elevations of the two rail lines and the short return around the west end](upper-rails.svg)

Use the hub floor as height zero. On both elevations east runs to the right. Read the inset at S9 from E26 through E42. The two squares at E26 show S10 and S11. Keep the three-wide opening at E33–35 for the steel walk.

1. Leave the lower rail in place. Match the post caps to the graphite or blue below. The northwest corner at E26 S9 takes one full gold-edged glass block so the two panes can meet it at right angles.
2. Above the balcony, start at the existing frame at E46 and work west. Repeat Neon, silver, Neon, graphite to E26. Hang graphite and a lamp below each graphite joint. Fit a silver bracket one block inward. Leave the Fluix cable accessible from the south lane.
3. Alternate whole bays of gold-edged panes and Modern Fence. Fit each pane on top of the lower glass. At the tower, keep the sign and bring the short north post up to the last pane with two full glass blocks.
4. Fit the east eaves between the existing frames. The first bay is four blocks wide, followed by two five-block bays. Fit Neon at the ends and silver in the middle. Keep both lanes open below.

## Open route

All **300 blocks** match the plan. Both lanes were walked from east 72 to the first tower landing at east 78 and back. The two temporary guards are gone. All eight changes in the table below have been made.

The [field survey](progress.json) records 104 walking positions, including the two existing sills and the two tower treads. Measured block light ranges from 9 to 14. The [west span](west-span.svg) and [east span](east-span.svg) show readings by lane. See the [lighting plan](lighting.svg) for the eight Aqua Lamps.

The Fluix line follows the ceiling beam and turns down along the tower pier. At east 76, south 11, the north facade at height −6 currently guards the landing. Fit an independent guard before removing that facade. Check both walking lanes and verify the vault connection after any change to the riser.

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
