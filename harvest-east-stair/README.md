# Harvest East Stair

**Built** · House crew · Revision 1

Anchor at the curb stone one block north of the lower east lane’s last gold lamp. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Enter from the west and turn north to climb seven rises to the upper oak path. The west glass edge hangs over the existing walkway.

Both approaches and all seven rises were walked in both directions after the 25 glass guards were installed. The stair measured 11–13 block light.

## Construction order

1. **turn** (3) Recover the single curb stone immediately north of the lamp. Fit the east-facing step and guard its outer side.
2. **flight** (11) Turn north. Fit the first step on the existing stone. Add a support under each subsequent step. Recess the light beneath the fifth north-facing step.
3. **guards** (24) Raise both glass edges with the steps. Keep two blocks of clear space above the lower lane.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| F | `undergroundbiomes:igneous_stone_stairs_east` | 1 | half=bottom, shape=straight, type=black_granite, facing=east | 1 |
| G | `chisel:glass` | 4 | variation=4 | 25 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
| N | `undergroundbiomes:igneous_stone_stairs_north` | 1 | half=bottom, shape=straight, type=black_granite, facing=north | 6 |
| S | `chisel:tyrian` | 15 | variation=15 | 5 |
| T | `chisel:cobblestone` | 7 | variation=7 | 0 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 0, 0, 0 | T | Recover the curb block before fitting the bottom step. |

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

### Y +8

![Layer 8](layer-8.svg)
