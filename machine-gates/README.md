# Machine Gates

**Built** · House lead · Revision 3

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Use the same anchor as the lift lobby. The machine floor lies north and crops lie south. Test each entrance in both directions.

## Construction order

1. **piers** (28) Work one pier at a time. Replace the marked stair with a stone foot. Fit the lower band, then work down from the stone cap.
2. **beam** (15) Bridge all five bays in blue Tyrian at the upper stair line.
3. **keys** (15) Center a lamp over each three-wide opening. Fit silver panels to either side.
4. **shoulders** (9) Fit the nine dark shoulders, leaving the west end open above the crossing. Walk from the machine floor onto the side path and return.
5. **floor** (4) Exchange the four marked oak floor tiles for lamps. Match the center line of each pier and check the walk without temporary lighting.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 15 |
| E | `chisel:tyrian` | 13 | variation=13 | 9 |
| J | `chisel:factory` | 15 | variation=15 | 12 |
| L | `chisel:glowstone1` | 15 | variation=15 | 9 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 6 | facing=north, half=bottom, shape=straight, type=komatiite | 0 |
| O | `chisel:planks-oak` | 0 | variation=0 | 0 |
| S | `chisel:tyrian` | 15 | variation=15 | 10 |
| T | `chisel:cobblestone` | 7 | variation=7 | 8 |
| U | `chisel:factory` | 14 | variation=14 | 8 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -16, 0, -2 | N | Replace with stone footing |
| -12, 0, -2 | N | Replace with stone footing |
| -8, 0, -2 | N | Replace with stone footing |
| -4, 0, -2 | N | Replace with stone footing |
| -16, -1, 0 | O | Exchange for a flush field lamp |
| -12, -1, 0 | O | Exchange for a flush field lamp |
| -8, -1, 0 | O | Exchange for a flush field lamp |
| -4, -1, 0 | O | Exchange for a flush field lamp |
| -19, 4, -2 | E | Remove this single shoulder so the player can climb onto the west walk. Reuse it in the lookout threshold. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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

### Y +6

![Layer 6](layer-6.svg)
