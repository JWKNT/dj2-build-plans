# North Stair

**Built** · House lead · Revision 1

Anchor at the bottom center tread going up to the north roof. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Face north from the workshop. The steps rise to a three-wide landing that turns east. The schematic includes the new side panels, lamps and treads. Keep the existing foundations.

## Workshop approach

**Built** · All 34 tiles checked in place.

![Plan of the lower walkway from the North Stair to the chest](approach.svg)

The silver band leads from the west hall to the workshop. The first lamp marks the turn to the stairs. The third sits in front of the chest. The glass rail is on the south side.

Align the [Java structure](approach.nbt) two blocks west, one down and one south of the bottom center tread. The [tile list](approach.json) records the original cobblestone, each replacement and the light above it. The 34 walking positions measured 11 to 14 block light.

The path is one block thick. Keep the aisle clear and stand on a neighboring solid tile. Replace each tile against the far edge of its opening before moving on. Leave the supports under the counter and the glass rail in place.

## Side window

**Current opening** · The [Repair Walk](../me-hub/#repair-walk) passes through the lower part of this window. Leave the third and fourth columns east of the center tread open from tread height through two blocks above it. Keep the four upper panes. The [doorway list](../me-hub/repair-walk.json) supersedes those six cells in the original window below.

**Built** · Keep the center three columns open for the stair. Face north from the workshop, with the window on your right.

The [25 blocks](window.json) include a blue sill, silver Tyrian jambs, two Neon lights and eight clear glass blocks. Align the [structure](window.nbt) two blocks west of the first center tread, at its height. All positions are in the plane of that tread.

With both lamps in place and the torch removed, the 31 approach tiles nearest the window measured 12 to 14 block light. Each entry in `walk` gives the east and south offsets followed by light at foot height.

Glaze the two open columns before changing the sill. The east end sits behind the counter. For access from the aisle, lift the Factory panel and graphite block in front of it. Fit the blue block, then replace the graphite and panel. Leave the floor, stairs and glass rail intact.

## Landing floor

![Marble path from the stair head through the skylight](landing.svg)

Follow the marble east from the top step. The second lamp marks the turn south. The third sits under the skylight on the way to North Court.

The [landing plan](landing.json) covers 41 tiles, including the 24 shared with [Court Canopy](../court-canopy/). Count those tiles once. Align the [structure](landing.nbt) one block west, five up and eight north of the bottom center tread.

The floor spans an open space. Stand on an adjacent tile and replace one block at a time against the far edge. Keep the path clear while working. All 44 positions on the finished approach have three clear blocks overhead and measured 12 to 14 block light at foot height.

## Glass balcony

![Balcony rail, stair opening and path toward North Court](balcony.svg)

At the top of the stairs, turn right for the view over [Aster Hall](../me-hub/). The three silver posts on the north rail line up with the lights at the stair entrance and the turn toward [North Court](../north-court/).

Follow the [block list](balcony.json) for 24 Light glass blocks, ten silver Tyrian posts and six Neon lamps. Align the [structure](balcony.nbt) two blocks west, six up and nine north of the bottom center tread. Replace each of the 34 old cobblestone rail blocks individually. The two existing stair lamps and both [canopy supports](../court-canopy/) stay in place.

The three-wide turn and stairs remained clear. Before repaving, the 44 sampled walking positions measured 10 to 14 block light at foot height.

## Balcony edge

![North face and both side returns](edge.svg)

From the west crossing, look up at the north face. Three graphite blocks sit under the silver posts. Two amber lamps mark the centers of the glass spans. A third and fourth lamp turn the light around the corners.

The [edge plan](edge.json) covers 15 tiles at the same height as the landing. Align the [structure](edge.nbt) two west, five up and nine north of the bottom center tread. Work from below to keep the rails intact. Replace the old cobblestone one tile at a time, then remove all temporary supports.

## Stair lining

![Stepped section beneath the center treads and plan of the lining](lining.svg)

From the lower landing, look south. Two silver bands follow the steps down to WORKS. The small blue block at the west foot closes the gap between the wall and the existing blue trim.

The [29-block lining](lining.json) fits around all 18 original supports. Align the [structure](lining.nbt) two west, one down and six north of the bottom center tread. The center section shows the change in height. The side pieces sit one block higher than the middle three in the same row.

Work from a temporary platform below the stair. Fit the upper lamp first to light the approach, then close the gap at the foot. Fit the side pieces before the middle of each row. Work uphill and take the platform down behind you. All 18 steps remained clear and measured 9 to 14 block light.

## Workshop fascia

![Lamp alignment between the balcony and the workshop edge, looking south](fascia.svg)

**Built** · Look south from the Iris landing. The upper and lower pairs of lamps share the same east offsets. The balcony sits nine blocks closer to the viewer. The diagram shows the two faces separately.

The [22-block strip](fascia.json) runs along the wall directly below the bottom stair. Align the [Java structure](fascia.nbt) four blocks west and three down from the bottom center tread. The silver row sits against the underside of the floor. The graphite row hangs below it with a lamp on the centerline and another four blocks east.

For access from Iris, raise a temporary walkway over the graphite railing and light the return route. Attach each silver block to the floor above before hanging the lower row. Leave the railing, stair supports and waterfall intact.

## Construction order

1. **lights** (6) Fit four recessed lights along the edges of the stairs. Stand two matching lamps on the parapets at the top.
2. **wings** (16) Fill both triangular openings with marble. Step the blue band up toward the roof.
3. **stair** (18) Replace one tread at a time, working up one lane from the bottom. Keep clear of other players and verify the backing before each swap. Use golden corners at the top and bottom.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 4 |
| D | `undergroundbiomes:sedimentary_stone_stairs_north` | 5 | facing=north, half=bottom, shape=straight, type=dolomite | 14 |
| K | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 4 |
| L | `chisel:glowstone1` | 15 | variation=15 | 6 |
| M | `chisel:marble2` | 7 | variation=7 | 12 |
| Y | `minecraft:stone_stairs` | 3 | half=bottom, shape=straight, facing=north | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 0, 0 | Y | Replace with the stair shown at the same offset. |
| 0, 0, 0 | Y | Replace with the stair shown at the same offset. |
| 1, 0, 0 | Y | Replace with the stair shown at the same offset. |
| -1, 1, -1 | Y | Replace with the stair shown at the same offset. |
| 0, 1, -1 | Y | Replace with the stair shown at the same offset. |
| 1, 1, -1 | Y | Replace with the stair shown at the same offset. |
| -1, 2, -2 | Y | Replace with the stair shown at the same offset. |
| 0, 2, -2 | Y | Replace with the stair shown at the same offset. |
| 1, 2, -2 | Y | Replace with the stair shown at the same offset. |
| -1, 3, -3 | Y | Replace with the stair shown at the same offset. |
| 0, 3, -3 | Y | Replace with the stair shown at the same offset. |
| 1, 3, -3 | Y | Replace with the stair shown at the same offset. |
| -1, 4, -4 | Y | Replace with the stair shown at the same offset. |
| 0, 4, -4 | Y | Replace with the stair shown at the same offset. |
| 1, 4, -4 | Y | Replace with the stair shown at the same offset. |
| -1, 5, -5 | Y | Replace with the stair shown at the same offset. |
| 0, 5, -5 | Y | Replace with the stair shown at the same offset. |
| 1, 5, -5 | Y | Replace with the stair shown at the same offset. |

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
