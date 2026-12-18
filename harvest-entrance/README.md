# Harvest Entrance

**Built** · House crew · Revision 1

Anchor at the space directly above the oak floor at the foot of the komatiite stair aligned with the coke oven aisle. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The direct route from the farm to storage runs north through the east opening, then east up the machine hall step. Both newly opened stairs were walked in both directions.
The landings measured 12 block light. The floor by the squeezer measured 10 to 12 after the second pair went up. Check the existing blocks in the change list before rebuilding. The structure includes six air cells.

## Construction order

1. **lamps** (2) Replace the two beam ends with gold lamps before removing the torches.
2. **clear** (6) Remove both torches and bases. A marks clear air in the finished build. Keep three blocks of headroom over each landing.
3. **aisle** (2) Fit two matching lights under the factory beams three blocks north, clear of the squeezer wires.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `minecraft:air` | 0 |  | 6 |
| F | `chisel:factory1` | 3 | variation=3 | 0 |
| H | `chisel:factory1` | 0 | variation=0 | 0 |
| L | `chisel:glowstone1` | 15 | variation=15 | 4 |
| P | `chisel:factory` | 15 | variation=15 | 0 |
| R | `minecraft:torch` | 5 | facing=up | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 2, 0 | H | Recover the hanging cap. |
| 0, 3, 0 | P | Replace the end of the beam with a gold lamp. |
| 0, 1, 0 | R | Recover the upright torch. |
| 0, 0, 0 | F | Lift the post and keep the oak floor below. |
| -4, 2, 0 | H | Recover the hanging cap. |
| -4, 3, 0 | P | Replace the end of the beam with a gold lamp. |
| -4, 1, 0 | R | Recover the upright torch. |
| -4, 0, 0 | F | Lift the post and keep the oak floor below. |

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

## From storage

The [sign](heading.json) at the Galley turn uses its own anchor. Mount it two blocks above the floor on the north face of the factory column. [Sign structure](heading.nbt)

> FARM STAIRS<br>
> - - - + - - -<br>
> Turn right<br>
> Via the Galley
