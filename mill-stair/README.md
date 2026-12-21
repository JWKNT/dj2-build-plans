# Mill Stair

**Built** · Lead builder · Revision 2

Anchor at the center komatiite tread beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt) · [Power route](../press-canopy/power.json)

Two ceiling relays carry the press and mill supply across three overhead spans with two short insulated drops. Keep their path clear when building. Use `python3 lookup.py mill-stair X Y Z --reserved` with the stair anchor to locate every occupied cell.

The stair joins the press hall to the upper workshop. A glass landing reveals the gallery below. Keep three blocks of headroom above the landing.
The lamp at the foot of the stair lights both the oak approach and the gallery below. A coral cross marks removal. The structure file contains only the finished blocks. Check the change list for replacements.

The [crusher bypass](../press-canopy/#crusher-bypass) carries power behind the two clear lanes. The oak tile at `(-4, -1, 10)` and the Factory grille at `(-4, 4, 10)` support the relays on their south faces. Keep both in place.

## Silver turn

From [North Stair](../north-stair/) follow the silver stripe south, then turn right at the furnace. The last silver tile marks the glass lane above the wheel. Either lane leads to the [crusher bypass](../press-canopy/#crusher-bypass).

The [five floor markers](turn.json) replace cobblestone above a live wire. Align the [structure](turn.nbt) six north of the center tread at its height. Exchange one tile at a time from an adjacent tile. Keep the graphite backing, glass and waterwheel in place.

## Waterwheel opening

**Built** · Face west from the workshop. The two lamps mark the axle height. Keep the landing glass and graphite guard.

![Frame around the waterwheel, seen from the glass landing](wheel.svg)

The [work list](wheel.json) gives offsets from the same center tread. The [structure](wheel.nbt) contains the twelve frame blocks. Its lowest northwest corner is two west, one up and six north of the tread. The wheel stays one block farther west.

1. Check all eleven old stones in `previous`. Leave the four corner blocks and the ceiling in place. Water runs behind the south corners and over the wheel.
2. From the dry side, open the center column. Keep the wheel and its connections clear. The nine spaces in `opening` should be empty when finished.
3. Fit the top and bottom rows and the two lamp posts. Build against the stone frame, keeping tools off the paddles. Check the water, wheel, wiring and stair clearance from the landing.

The [landing extension](infill.json) fills two gaps north of the inset lamp with steel-framed glass. Its [structure](infill.nbt) starts one west and six north of the center tread at tread height. Fit the glass before stepping north of the lamp. Return the graphite guard to the top of the lamp after servicing the wheel.

The 13 positions in `walk` have three clear blocks overhead. Measured block light ranged from 10 to 13. The final survey matched the previous wheel and water states.

## Construction order

1. **retain** (1) Keep the original north-facing tread. Check the two stone supports on the east and both blocks under the upper sill.
2. **deck** (6) Fit five steel-framed glass panels over the open drop and a flush lamp at the north return. Verify hidden cells from below first.
3. **guard** (1) Close the open northwest corner against the existing glass partition with a dark Tyrian rail.
4. **lintel** (4) Set the center light and dark crown. Take down the column and reuse its two brass end caps on either side of the light.
5. **stair** (2) Open the three-wide passage. Fit both outer treads facing north and clear the upper sill last. Test both directions and light levels.
6. **threshold** (2) Place the glass backing from the lower gallery. In the press hall, recess one light in the oak floor on the center line. Verify lighting before removing temporary torches.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| I | `undergroundbiomes:igneous_stone_stairs_north` | 14 | facing=north, half=top, shape=straight, type=komatiite | 0 |
| J | `chisel:cobblestone2` | 0 | variation=0 | 0 |
| K | `chisel:factory1` | 3 | variation=3 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 3 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 3 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| Q | `chisel:cobblestone2` | 9 | variation=9 | 0 |
| U | `chisel:factory1` | 0 | variation=0 | 0 |
| V | `chisel:factory` | 15 | variation=15 | 0 |
| Y | `minecraft:torch` | 3 | facing=south | 0 |
| Z | `chisel:glass` | 9 | variation=9 | 6 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 1, 1, 2 | Y | Recover after the lintel lamp is live |
| 1, 4, 1 | K | Reuse both end caps in the lintel and store the other panels |
| 1, 3, 1 | V | Reuse both end caps in the lintel and store the other panels |
| 1, 2, 1 | V | Reuse both end caps in the lintel and store the other panels |
| 1, 1, 1 | U | Reuse both end caps in the lintel and store the other panels |
| 1, 0, 1 | K | Reuse both end caps in the lintel and store the other panels |
| -1, 4, 0 | J | Exchange for a recovered cap |
| 1, 4, 0 | J | Exchange for a recovered cap |
| -1, 3, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| 1, 3, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| -1, 2, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| 1, 2, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| -1, 1, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| 1, 1, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| -1, 0, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| 1, 0, 0 | J | Open only over a finished deck and fit the stair immediately after lifting the foot |
| 0, 3, 0 | J | Clear under the new lintel |
| 0, 2, 0 | I | Recover this inverted stair for one side of the flight |
| 0, 1, -1 | Q | Remove only after confirming glass underneath |
| 0, 1, -3 | J | Open the upper landing last |
| 1, 1, -3 | J | Open the upper landing last |
| 0, -1, 1 | O | Confirm the glass backing from the gallery before fitting the flush lamp |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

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
