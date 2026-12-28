# Cactus Court

**Built** · House lead and workshop · Revision 3

Anchor at the soil directly beneath the oak. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

## Cactus return

[Service walk, conduit path and drawer](return.json) · [Farm counter](../hub-service-walk/farming/#farm-storage-counter)

![Cactus return path and drawer assignments](return.svg)
The collection chest on the north edge feeds the white farm line. Open the chest from the nursery aisle. Other items stay in the chest. The first part of the block file uses the oak as its origin. Only the counter section uses the north Farming Station.

1. Extend the graphite base one block west of the egg cabinet. Fit a full-depth spruce drawer facing south. Lock it while empty, insert one cactus and apply a void upgrade. Check the lock again.
2. Follow the [service walk](#service-walk) beneath the orchard. Six Neon tiles mark the approach, bend and end. The original 27 tiles in the return file form part of the completed deck.
3. Replace only the stone directly under the chest with an Ender IO item conduit. Open its upward port before extending the drop. Set it to extract on white with a cactus whitelist, metadata on, ore dictionary off and insert disabled.
4. Run the exposed line down, north and then west. Check that the hopper still feeds the chest. Set extraction to always active and connect the last segment to the east side of the farm line. Check the cactus drawer and confirm unrelated items remain in the chest.

The 38 conduits share the existing storage bus. No additional channels are needed.

## Service walk

[Completed deck, guardrails and light readings](service-walk.json) · [Java structure](service-walk.nbt)

![Service deck and railing seen from above](service-walk.svg)

Enter from the lower farm gallery. Follow the row of lamps east and turn right at the fifth lamp. The last lamp is directly beneath the collection chest. The end of the walk gives access to the lower elbow of the conduit.

The structure starts nine blocks west and six below the oak soil. For repairs, check the 78 deck tiles before fitting the 13 graphite posts and 40 steel-framed glass blocks. The raised edges leave the center lane clear. The stone guard at the gallery entrance has been removed. Leave that opening clear once both sides are protected.

Block light across the 25 center tiles measured 12 to 14. The exposed item line runs above the north rail and ends over the center of the short walk.

## Cactus house

[Block positions](house.json) · [Java structure](house.nbt) · [Walk and planting beds](../nursery/cactus-walk/)

![Cactus house walls and light positions](house.svg)

Build this layer after the shared glazing and Cactus Walk. The raised glass keeps outward drops inside the water tray. Start on the paving in front of the chest. Raise the north and south walls with blue Tyrian corners, then fill the two side openings on each side of the stone arch. The blue corners are shared between faces. The highest course leaves a three-block window above the chest and another on the opposite wall.

Use the four scaffold positions from the block file. Remove each scaffold before moving to the next side. Above the blue posts on the outer walk, swap the 11 torches for Neon. The finished walk measured 9 to 13 block light across 92 paving positions. Keep both crop beds clear.

For access, stand at east 11, south 3 in the nursery and look below the steel frame. The chest opens from there. The hopper feeds it from the south. After the last wall went up, the chest count rose from 131 to 132 cactus during the collection check.

## Finished rail

Use the [shared glazing layer](../nursery/glazing.json) for the 24 blocks in the upper ring at height +2. This rail now matches the Steel-Framed Glass around the nursery. Keep the water channel and hopper intact. The builder checked pickup before and after the change. A test item from the southwest corner reached the north chest both times.

Revision 3 uses one central lamp. All four corner drops reached the north chest in a single collection test.
The north chest opens onto the birch walk. A raised, unbroken channel passes beneath all four planting pads.
The drawing shows the filled channel. Use the two marked sources only. Remove staging blocks from the water layer and check all four approaches before planting.
Keep the north chest accessible. Leave the four base plants intact. The two fence posts harvest the second growth. Check the water and hopper before moving the glass.

## Construction order

1. **border** (24) Set the four Factory corners and the stone perimeter.
2. **floor** (25) Keep the oak deck continuous under the machine.
3. **rim** (22) Frame the lower course with glass except for the two entry cells.
4. **tray** (24) Bed the channel in white marble. Leave the center cell in the north row open for the hopper.
5. **pads** (4) Place Tyrian on temporary supports above the channel. Remove all four supports.
6. **sill** (1) Close the left opening beside the chest after leaving the tray.
7. **pickup** (2) Face the chest north toward the nursery. Sneak against its south face to connect the hopper. Check the output direction.
8. **glass** (24) Complete the upper ring in clear glass. Open the chest to verify lid clearance.
9. **arch** (17) Rise from the middle of each side. Turn the stepped marble shoulders inward. Set one light in the crown with blue Tyrian caps to the north and south.
10. **breakers** (2) Hang two oak fence posts from the ends of the ridge, level with the second growth.
11. **sand** (4) Seat one sand block on each pad.
12. **stream** (25) Place sources only at (9,2,10) and (13,2,10). Numbers 1 through 6 are expected flow levels. Test pickup on each side.
13. **plants** (4) Plant the four cacti last and check the chest after growth.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| 0 | `minecraft:water` | 0 | level=0 | 2 |
| 1 | `minecraft:water` | 1 | level=1 | 4 |
| 2 | `minecraft:water` | 2 | level=2 | 5 |
| 3 | `minecraft:water` | 3 | level=3 | 5 |
| 4 | `minecraft:water` | 4 | level=4 | 5 |
| 5 | `minecraft:water` | 5 | level=5 | 3 |
| 6 | `minecraft:water` | 6 | level=6 | 1 |
| B | `chisel:tyrian` | 11 | variation=11 | 6 |
| C | `minecraft:chest` | 2 | facing=north | 1 |
| D | `chisel:cobblestone2` | 0 | variation=0 | 8 |
| F | `chisel:glass` | 9 | variation=9 | 22 |
| G | `minecraft:glass` | 0 |  | 24 |
| H | `minecraft:hopper` | 2 | enabled=true, facing=north | 1 |
| J | `chisel:factory` | 13 | variation=13 | 4 |
| K | `minecraft:cactus` | 0 | age=0 | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| M | `chisel:marble2` | 7 | variation=7 | 30 |
| O | `chisel:planks-oak` | 0 | variation=0 | 25 |
| R | `minecraft:fence` | 0 | east=false, west=false, north=false, south=false | 2 |
| S | `minecraft:sand` | 0 | variant=sand | 4 |
| T | `chisel:cobblestone` | 7 | variation=7 | 21 |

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
