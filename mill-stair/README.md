# Mill Stair

**Surveyed** · Lead builder · Revision 1

Anchor at the bottom komatiite stair in the blind recess beside the waterwheel window. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The stair joins the press hall to the upper workshop. A glass landing reveals the gallery below. Keep three blocks of headroom above the landing.
The lead builder owns all cuts. This drawing is for coordination until the deck supports have been inspected. A coral cross marks removal. The structure file contains only the finished blocks. Check the change list for replacements.

## Construction order

1. **retain** (1) Keep the original north-facing tread. Check the two stone supports on the east and both blocks under the upper sill.
2. **deck** (6) Fit five steel-framed glass panels over the open drop and a flush lamp at the north return. Verify hidden cells from below first.
3. **guard** (1) Close the open northwest corner against the existing glass partition with a dark Tyrian rail.
4. **lintel** (4) Set the center light and dark crown. Take down the column and reuse its two brass end caps on either side of the light.
5. **stair** (2) Open the three-wide passage. Fit both outer treads facing north and clear the upper sill last. Test both directions and light levels.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| I | `undergroundbiomes:igneous_stone_stairs_north` | 14 | facing=north, half=top, shape=straight, type=komatiite | 0 |
| J | `chisel:cobblestone2` | 0 | variation=0 | 0 |
| K | `chisel:factory1` | 3 | variation=3 | 2 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 3 |
| Q | `chisel:cobblestone2` | 9 | variation=9 | 0 |
| U | `chisel:factory1` | 0 | variation=0 | 0 |
| V | `chisel:factory` | 15 | variation=15 | 0 |
| Y | `minecraft:torch` | 3 | facing=south | 0 |
| Z | `chisel:glass` | 9 | variation=9 | 5 |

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
